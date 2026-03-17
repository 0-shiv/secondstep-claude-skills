# N-Gram Methodology

## Overview

N-gram analysis is a text mining technique that extracts recurring word patterns from search term data. Instead of reviewing thousands of individual search terms, N-gram analysis compresses the data into root patterns, revealing the underlying words and phrases causing waste.

## What is an N-Gram?

An N-gram is a contiguous sequence of N words from a given text:
- **1-gram (unigram)**: Single words — "free", "jobs", "software"
- **2-gram (bigram)**: Two consecutive words — "free trial", "how to", "near me"
- **3-gram (trigram)**: Three consecutive words — "how to make", "free online course", "jobs near me"

## The Process

### 1. Tokenization
Split each search term into individual words. "best crm software for small business" becomes ["best", "crm", "software", "for", "small", "business"].

### 2. Stop Word Removal
Remove common words that add no analytical value: a, an, the, and, or, in, on, at, to, for, of, is, it. Never remove intent-carrying words like "free", "how", "what", "cheap", "best".

### 3. N-Gram Extraction
Generate all possible N-grams for each search term and aggregate metrics across the dataset.

### 4. Metric Aggregation
For each N-gram, sum: impressions, clicks, cost, conversions, conversion value across all search terms containing that N-gram.

### 5. Waste Scoring
Calculate a 0-100 waste score based on: cost proportion (40%), conversion absence (30%), frequency (20%), CTR anomaly (10%).

### 6. Prioritization
Sort by waste score. Tier 1 (70-100) = immediate negatives. Tier 2 (40-69) = strong candidates. Tier 3 (20-39) = monitor. Tier 4 (0-19) = keep.

## Why N-Grams Beat Individual Term Review

A search term report might contain 2,000 terms. Reviewing each individually takes hours. N-gram analysis reveals that 47 of those terms contain "free" — costing $340/month with zero conversions. One negative keyword ("free") eliminates all 47 at once.

N-gram analysis finds the forest. Individual term review gets lost in the trees.
