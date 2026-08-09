export const config = { runtime: 'edge' };

/* Primary model first; if Anthropic reports it overloaded (529) or rate-limited
   (429) after retries, fall back to the next model in the chain. */
const MODELS = ['claude-sonnet-5', 'claude-haiku-4-5'];
const RETRIES_PER_MODEL = 2;

/* Server-side web search: lets the Guide check current information — a General
   Conference decision, a bishop's assignment, this year's connectional dates —
   and cite where it came from. Domains are limited to official AME sources,
   AME-related institutions, sister Methodist bodies, Scripture references and
   reputable historical archives. */
const WEB_SEARCH = {
  type: 'web_search_20250305',
  name: 'web_search',
  max_uses: 4,
  allowed_domains: [
    'ame-church.com', 'amecpublishing.com', 'thechristianrecorder.com',
    'amechurchreview.com', 'wmsame.org', 'amelay.org',
    'payne.edu', 'wilberforce.edu', 'allenuniversity.edu', 'ewc.edu',
    'pqc.edu', 'shortercollege.edu', 'itc.edu',
    'umc.org', 'amez.org', 'thecmechurch.org', 'wesleyan.org',
    'biblegateway.com', 'bible-api.com', 'biblehub.com', 'blueletterbible.org',
    'ccel.org', 'christianitytoday.com', 'religionnews.com', 'pewresearch.org',
    'britannica.com', 'blackpast.org', 'nmaahc.si.edu', 'loc.gov', 'archives.gov',
    'naacp.org', 'kinginstitute.stanford.edu'
  ]
};

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

export default async function handler(req) {
  if (req.method !== 'POST') return new Response('Method not allowed', { status: 405 });

  const { messages, system, max_tokens = 8192, search = true } = await req.json();

  const body = (model) => JSON.stringify({
    model,
    max_tokens,
    system,
    messages,
    stream: true,
    ...(search ? { tools: [WEB_SEARCH] } : {})
  });

  let last = null;

  for (const model of MODELS) {
    for (let attempt = 0; attempt <= RETRIES_PER_MODEL; attempt++) {
      const upstream = await fetch('https://api.anthropic.com/v1/messages', {
        method: 'POST',
        headers: {
          'content-type': 'application/json',
          'x-api-key': process.env.ANTHROPIC_API_KEY,
          'anthropic-version': '2023-06-01',
        },
        body: body(model),
      });

      if (upstream.ok) {
        return new Response(upstream.body, {
          headers: {
            'content-type': 'text/event-stream',
            'cache-control': 'no-cache',
            'connection': 'keep-alive',
            'x-model': model,
          },
        });
      }

      last = upstream;

      if (upstream.status === 529 || upstream.status === 429) {
        if (attempt < RETRIES_PER_MODEL) await sleep(500 * (attempt + 1));
        continue;
      }

      /* If web search isn't enabled on this account, retry once without it
         rather than failing the request outright. */
      if (upstream.status === 400 && search) {
        const retry = await fetch('https://api.anthropic.com/v1/messages', {
          method: 'POST',
          headers: {
            'content-type': 'application/json',
            'x-api-key': process.env.ANTHROPIC_API_KEY,
            'anthropic-version': '2023-06-01',
          },
          body: JSON.stringify({ model, max_tokens, system, messages, stream: true }),
        });
        if (retry.ok) {
          return new Response(retry.body, {
            headers: {
              'content-type': 'text/event-stream',
              'cache-control': 'no-cache',
              'connection': 'keep-alive',
              'x-model': model,
              'x-search': 'disabled',
            },
          });
        }
        last = retry;
      }

      return new Response(last.body, {
        status: last.status,
        headers: { 'content-type': 'application/json' },
      });
    }
  }

  return new Response(last ? last.body : JSON.stringify({ error: { message: 'Overloaded' } }), {
    status: last ? last.status : 529,
    headers: { 'content-type': 'application/json' },
  });
}
