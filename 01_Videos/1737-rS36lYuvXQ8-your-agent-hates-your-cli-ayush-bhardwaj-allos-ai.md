---
video_id: rS36lYuvXQ8
playlist_index: 1737
title: "Your Agent Hates Your CLI - Ayush Bhardwaj, Allos AI"
channel: "AI Engineer"
url: "https://www.youtube.com/watch?v=rS36lYuvXQ8"
duration: "12:20"
duration_seconds: 740
view_count: 2900
transcript_status: auto_en_orig
transcript_path: "99_Meta/transcripts/plain/rS36lYuvXQ8.txt"
themes:
  - "Coding Agents"
  - "Agent Architecture"
  - "Evals & Reliability"
ingested_at: 2026-11-26T11:17:31+00:00
source_inventory: "/tmp/ai-engineer-videos.jsonl"
summary: "Ayush Bhardwaj shares a practical take on Your Agent Hates Your CLI. Key angle: focuses on agent design and orchestration; touches MCP and tool integration."
---

# Your Agent Hates Your CLI - Ayush Bhardwaj, Allos AI

## Summary
Ayush Bhardwaj shares a practical take on Your Agent Hates Your CLI. Key angle: focuses on agent design and orchestration; touches MCP and tool integration.

## Why it matters
- Helps map the current AI engineering landscape into reusable patterns, tradeoffs, and case studies.
- Useful as raw material for theme synthesis and future book chapters.

## Metadata
- Video: https://www.youtube.com/watch?v=rS36lYuvXQ8
- Duration: 12:20
- Playlist index: 1737
- Transcript status: `auto_en_orig`

## Theme hooks
- [[Coding Agents]]
- [[Agent Architecture]]
- [[Evals & Reliability]]


## Transcript excerpt
> Hi, I am Ayush. I built a CLI that let your agent reuse context from your past session across tools. While improving it, I realized why my agent secretly hated my CLI and what you can do about yours. Cloud code wanted one setting from a docs page, so it downloaded the whole page, grabbed it, and kept the result at 40 lines. Codix wanted to know how many dependencies were vulnerable. It asked the whole JSON report and kept the last 40 lines where this report puts the totals. Cursor ran a test suite, found one failure, and kept the last 80 lines. All three cuts kept the information shown here, each one coded in an assumption about where the answer sits in the output that can hide friction...

## Transcript notes
- Full cleaned transcript: [[99_Meta/transcripts/plain/rS36lYuvXQ8.txt]]

## Book angles
- Could support a chapter/section on **Coding Agents**.
- Could support a chapter/section on **Agent Architecture**.
- Could support a chapter/section on **Evals & Reliability**.
