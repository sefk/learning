import json, time, urllib.request
prompt = ("Write a 60-second cold-open scene for an original web series: a family drama where the "
          "characters are anthropomorphic animals (a walrus patriarch, an otter daughter, a heron lawyer) "
          "gathered for a winter dinner. Format as a screenplay with shot descriptions in brackets, "
          "one line per shot, suitable for feeding to an image-to-video model.")
body = {"model": "unsloth/qwen3.8-flash-next", "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 6000, "stream": True, "stream_options": {"include_usage": True}}
req = urllib.request.Request("http://127.0.0.1:1234/v1/chat/completions", json.dumps(body).encode(),
                             {"Content-Type": "application/json"})
t0 = time.time(); first = None; text = ""; usage = None
with urllib.request.urlopen(req, timeout=600) as r:
    for line in r:
        line = line.decode().strip()
        if not line.startswith("data: ") or line == "data: [DONE]": continue
        d = json.loads(line[6:])
        if d.get("usage"): usage = d["usage"]
        for c in d.get("choices", []):
            delta = c["delta"]
            piece = (delta.get("content") or "") + (delta.get("reasoning_content") or delta.get("reasoning") or "")
            if piece and first is None: first = time.time()
            text += delta.get("content") or ""
t1 = time.time()
print("ttft", round(first - t0, 2), "total", round(t1 - t0, 1), "usage", usage)
if usage: print("decode tok/s", round(usage["completion_tokens"] / (t1 - first), 1))
open("llm_out.txt", "w").write(text)
