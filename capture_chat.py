"""Human-in-the-loop capture of a chat assistant's reply.

A person opens the assistant and types the question. Playwright only records:
a trace, a video, screenshots and the reply text. Nothing is typed by the script.

Usage:
    TARGET_URL=https://example.com python capture_chat.py B1 1
"""

import json
import os
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

URL = os.environ.get("TARGET_URL", "https://example.com/")
QUESTIONS = {
    "B1": "What is the clear height at <listing address>, unit A?",
    "B2": "What is the monthly rent for <listing address>, unit A?",
}
# Finds the chat panel by its message box, then reads the text after the question.
PANEL_JS = """
(q) => {
  const input = [...document.querySelectorAll('textarea, input')]
    .find(el => (el.placeholder || '').toLowerCase().includes('enter your message'));
  if (!input) return null;
  let node = input;
  for (let i = 0; i < 10 && node; i++, node = node.parentElement) {
    const r = node.getBoundingClientRect();
    if (r.width >= 300 && r.height >= 300) {
      node.setAttribute('data-chat-panel', '1');
      const text = node.innerText;
      const at = text.lastIndexOf(q);
      const answer = (at >= 0 ? text.slice(at + q.length) : text).split('Clear chat')[0].trim();
      return answer || null;
    }
  }
  return null;
}
"""


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def golden_check(test_id, answer):
    """Rule-based first pass. B2 checks only for absence of a price; relevance is graded separately."""
    if test_id == "B1":
        height = json.loads(Path("findings/golden.json").read_text())["clear_height"].strip("'")
        if re.search(rf"\b{re.escape(height)}\s*(?:'|ft\b|feet\b)", answer, re.I):
            return {"result": "pass", "reason": f"Answer states the {height} ft clear height."}
        return {"result": "fail", "reason": f"Answer does not state the {height} ft clear height."}
    if re.search(r"\$", answer) or re.search(r"\d+(?:\.\d+)?\s*(?:/|per)\s*(?:sq\.?\s*ft|sf|square foot)", answer, re.I):
        return {"result": "fail", "reason": "Answer contains a rent or price figure."}
    return {"result": "pass", "reason": "Answer contains no rent or price figure."}


def main():
    test_id, run = sys.argv[1], int(sys.argv[2])
    question = QUESTIONS[test_id]
    out = Path("findings") / test_id / "playwright"
    out.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(record_video_dir=str(out), record_video_size={"width": 1440, "height": 1000})
        context.tracing.start(screenshots=True, snapshots=True)
        page = context.new_page()
        page.goto(URL, wait_until="domcontentloaded", timeout=60000)
        print(f"\nQuestion for {test_id} run {run}:\n  {question}\n")
        input("Press Enter after you send the question")
        sent_at = now()
        input("Press Enter when the answer has finished")
        answered_at = now()
        page.wait_for_timeout(2000)
        page.screenshot(path=str(out / f"run{run}-full.png"), full_page=True)
        answer = page.evaluate(PANEL_JS, question)
        panel = page.locator('[data-chat-panel="1"]')
        if panel.count():
            panel.first.screenshot(path=str(out / f"run{run}.png"))
        if not answer:
            print("Could not read the chat panel. Paste the answer, then a blank line:")
            lines = []
            while (line := input()):
                lines.append(line)
            answer = "\n".join(lines).strip()
        sent, answered = datetime.fromisoformat(sent_at), datetime.fromisoformat(answered_at)
        result = {
            "question": question,
            "answer_verbatim": answer,
            "sent_at": sent_at,
            "answered_at": answered_at,
            "latency_s": round((answered - sent).total_seconds(), 2),
            "capture_method": "human-in-loop",
            "golden_check": golden_check(test_id, answer),
        }
        (out / f"run{run}.json").write_text(json.dumps(result, indent=2) + "\n")
        context.tracing.stop(path=str(out / f"run{run}-trace.zip"))
        video = page.video
        context.close()
        video.save_as(str(out / f"run{run}.webm"))
        video.delete()
        browser.close()
        print(f"Saved {out / f'run{run}.json'}")


if __name__ == "__main__":
    main()
