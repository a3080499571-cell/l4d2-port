import json, os, urllib.request, urllib.error
errs = open('/tmp/errors.txt').read()
prompt = ("You are fixing a C++ Android port: nillerusr/source-engine (Source 2013) compiling leaked L4D2 2011-2012 game code. "
          "Here are the first build errors:\n" + errs + "\n\n"
          "Group by root cause and give the 5 highest-leverage concrete fixes (which include/typedef/definition to add or change, minimal C++). "
          "Be concise; list file paths and code snippets.")
models = ['mistral-ai/codestral-2501', 'deepseek/deepseek-v3-0324', 'openai/gpt-4o-mini']
txt = None; used = None
for m in models:
    try:
        body = json.dumps({'model': m, 'messages': [{'role': 'user', 'content': prompt}], 'temperature': 0.2})
        req = urllib.request.Request('https://models.github.ai/inference/chat/completions', data=body.encode(),
            headers={'Authorization': 'Bearer ' + os.environ['GH_TOKEN'], 'Content-Type': 'application/json', 'User-Agent': 'ai-fix'}, method='POST')
        resp = json.loads(urllib.request.urlopen(req, timeout=120).read())
        txt = resp['choices'][0]['message']['content']; used = m
        print('MODEL_USED', m); break
    except urllib.error.HTTPError as e:
        print('model failed', m, e.code, e.read()[:200])
    except Exception as e:
        print('model error', m, e)
if txt is None:
    raise SystemExit('all models failed')
open('/tmp/ai_suggestions.txt', 'w').write(txt)
print(txt[:4000])
with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as f:
    f.write('\nMODEL: ' + str(used) + '\n```\n' + txt[:8000] + '\n```\n')
