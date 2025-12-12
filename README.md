# 🎬 AI Trend Replication Lab  
### Recreating Viral Short-Form Video Formats Using AI (2025)  
**By Varsha Tolani**

This project extends the YouTube Shorts automation pipeline into a full **AI Trend Replication Lab**, designed to study and recreate weekly viral formats from **TikTok** and **Instagram Reels**.

It is built to mirror real-world creator workflows:  
→ Identify trends  
→ Analyze narrative styles  
→ Recreate visuals using AI systems  
→ Test what performs best  

This project is fully modular, making it ideal for experimentation, research, and automation of short-form content creation.

---

## 🚀 **What This Lab Does**

### 🔥 1. Weekly Viral Trend Analysis
Automatically collects weekly trend patterns such as:
- Hook → Problem → Twist structure  
- Fast-cut storytelling  
- Checklist-style educational reels  
- Meme remix formats  

(Implemented through `trend_collector.py`)

---

### 🎤 2. Narrative Hook Testing Engine
Trends often go viral because of the **first 1–2 seconds**.

This module tests:
- **Question hooks**  
- **Story hooks**  
- **Shock hooks**  
- **List hooks**  

(Implemented through `narrative_tester.py`)

Each hook generates an alternate version of the script to compare performance.

---

### 🎞 3. Editing Rhythm + Caption Structure System
Every trend has its own **visual grammar**.

This project analyzes & applies:
- Jump cuts / flash cuts / swipes  
- Fast / medium / slow pacing  
- Bold / highlighted / animated captions  

(Implemented through `editing_patterns.py`)

---

### 🎥 4. AI Generation Pipeline (Conceptual)
This repository includes **placeholders for AI video generation tools**, allowing you to demonstrate end-to-end flow without paid APIs:

| Tool | Used For | File |
|------|----------|------|
| **Pika Labs** | AI-generated clips | `pika_integration.py` |
| **Runway Gen-2** | Video expansion | `runway_integration.py` |
| **Synthesia** | Avatar narration | `synthesia_integration.py` |

These modules simulate the real workflow and can be replaced with actual API calls.

---

### 🧪 5. End-to-End Trend Replication Pipeline
`main.py` runs the complete system:

1. Fetch weekly trends  
2. Generate multiple hook-based script variations  
3. Pull editing pattern presets  
4. Create placeholder AI video outputs  
5. Log all stages for analysis  

---

## 📁 **Project Structure**

