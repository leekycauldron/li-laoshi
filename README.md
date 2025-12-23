# Li Laoshi Bot
v0.01 (Last Update: Dec 23, 2025)

A telegram bot to aid chinese learning.

## Current Features
- Read and Translate (Console only)

## Workflow
A program that runs at a specific time everyday.
1. Use LLM to generate a bunch of sentences
2. Pass some of those sentences into Eleven Labs for audio
3. Create a queue, mixing text sentences with audio sentences
4. Text the first message, wait for response, provide feedback, text second message
5. Add a feedback prompt for the user to provide any difficulties they had

_If no response from user that day, reset at midnight._

## Scheduling
As of the current version, scheduling is performed in a linear fashion, cycling through lessons 1-8 each day.

## Lessons
Each lesson follows the lesson curriculumn for UofT's EAS100Y (Introduction to Mandarin) using vocabulary words taken directly from the textbook.

## Features to add
- [ ] Listen and Translate
- [ ] Spaced-Repitition Learning (Scheduling Feature)
- [ ] Conversation Mode
- [ ] Learner Speaking (Through voice notes then calling)
- [ ] Webhooks (Activation & Feedback to Master system) (*For personal use*)

