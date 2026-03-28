# LLM Response Evaluator

## Overview
This project evaluates LLM-generated responses for real-world tasks rather than simply generating them. The first benchmark focuses on customer support response generation.

## Goal
The goal is to build a repeatable framework for comparing different LLM response strategies, prompts, or models using structured rubric-based evaluation.

## Current Scope
- Customer support benchmark with 20 prompts
- Evaluation rubric for response quality
- CSV-based pipeline for prompts, outputs, and human scores

## Evaluation Dimensions
- Helpfulness
- Clarity
- Tone
- Completeness
- Conciseness

## Planned Next Steps
- Add multiple response variants for each prompt
- Score responses manually using the rubric
- Analyze average scores and failure patterns
- Compare prompt strategies and later compare base vs fine-tuned models