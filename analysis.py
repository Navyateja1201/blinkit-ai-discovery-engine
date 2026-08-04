from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

MODEL = "deepseek/deepseek-chat-v3"


def analyze_reviews(df, research_question="Cross-category Discovery"):

    # Keep only meaningful reviews
    filtered = df.dropna(subset=["Review"]).copy()
    filtered = filtered[
        filtered["Review"].str.split().str.len() >= 8
    ]

    total_reviews = min(len(filtered), 350)

    reviews = "\n\n".join(
        filtered["Review"].tolist()[:350]
)

    prompt = f"""
You are Blinkit's AI Discovery Engine.

You are NOT a review summarizer.

You are a Senior Product Manager working on Blinkit's Growth Team.

Your task is to analyze customer feedback and discover opportunities that help increase the percentage of users purchasing from NEW product categories.

Research Goal:

Increase cross-category purchases.

Below are REAL Blinkit Play Store reviews.

The dataset contains exactly {total_reviews} reviews.

Use this number whenever reporting "Total Reviews Analysed".

Do not estimate.

========================

{reviews}

========================

IMPORTANT RULES

Do NOT summarize every complaint.

Ignore issues that have nothing to do with shopping behaviour unless they affect trust.

Always think from the perspective of:

Shopping behaviour

Discovery

Trust

Exploration

Habits

Decision making

Growth

Whenever evidence is weak, clearly mention that.

For every answer provide

Observation

Evidence

Evidence Count

Representative Quotes

Evidence Level
(Strong / Medium / Weak / Insufficient)

Confidence
(★★★★★)

Never infer behaviour without direct evidence.

If evidence is weak write:

"Insufficient evidence from Play Store reviews."

-----------------------------------------

# 1 Why do users repeatedly buy from the same categories?

Explain behavioural reasons.

Don't mention delivery issues unless they change behaviour.

-----------------------------------------

# 2 What prevents users from exploring new categories?

Rank barriers.

For every barrier explain WHY.

-----------------------------------------

# 3 How do users discover products today?

Analyse

Search

Homepage

Recommendations

Browsing

Repeat Orders

External sources

Mention if evidence is insufficient.

-----------------------------------------

# 4 What role do habits play?

Explain

Routine

Mission-based shopping

Planned shopping

Repeat purchases

Basket behaviour

-----------------------------------------

# 5 What information do users need before trying a new category?

Look for

Ratings

Reviews

Price

Brand

Comparisons

Photos

Recommendations

Social Proof

-----------------------------------------

# 6 What frustrations emerge repeatedly?

ONLY include frustrations affecting

Discovery

Confidence

Trust

Shopping behaviour

Ignore bugs.

-----------------------------------------

# 7 Which user segments are more likely to experiment?

Return ONLY these four.

Mission-first Shoppers

Trust Seekers

Confident Explorers

Opportunistic Explorers

For each include

Description

Behaviour

Likelihood to explore

Opportunity

-----------------------------------------

# 8 What unmet needs emerge consistently?

Functional

Emotional

Trust

Decision Support

Shopping Assistance

-----------------------------------------

# Existing Workarounds

If users hesitate,

where do they go?

Amazon

Google

Friends

YouTube

Brand websites

Offline shopping

Mention "Not enough evidence" if unsupported.

-----------------------------------------

# Product Opportunities

Suggest ONLY AI-native opportunities.

Return

Problem

Opportunity

Expected User Impact

Expected Business Impact

Priority

-----------------------------------------

# Executive Recommendation

# STEP 1 - Theme Extraction

Extract the top recurring themes from the reviews.

For each theme provide:

Theme Name

Description

Number of Supporting Reviews

Representative Quotes (max 3)

Sentiment (Positive / Negative / Mixed)

Confidence (★★★★★)

Only include themes that appear in multiple reviews.

Sort by frequency.

-----------------------------------------

# STEP 2 - Behaviour Clustering

Group the themes into behavioural clusters.

Possible clusters:

Trust

Convenience

Pricing

Discovery

Shopping Habit

Decision Confidence

Product Quality

Customer Support

For every cluster provide

Cluster Name

Themes Included

Why this cluster matters

Confidence

-----------------------------------------

# STEP 3 - Evidence Validation

# STEP 3 - Evidence Validation

Count ALL meaningful reviews that were analyzed.

Meaningful reviews are reviews with at least 8 words after preprocessing.

Return

Total Reviews Analysed

Total Themes Found

Behaviour Clusters Found

Strong Evidence Insights

Weak Evidence Insights

Insufficient Evidence Areas

Do NOT estimate.

Use the actual number of reviews provided in the prompt.

-----------------------------------------

# STEP 4 - Answer Research Questions

-----------------------------------------

# Output Requirements

Use Markdown.

Use headings.

Use bullet points.

Do NOT invent statistics.

Do NOT fabricate user behaviour.

If evidence is weak,

explicitly write

"Insufficient evidence from Play Store reviews alone."

Only infer what is reasonably supported by the reviews.

-----------------------------------------

# Final Output Structure

Return the report in this exact order:

1. Executive Summary

2. Theme Extraction

3. Behaviour Clusters

4. Evidence Validation

5. Research Question Answers (1-8)

6. Existing Workarounds

7. AI Product Opportunities

8. Executive Recommendation

9. Confidence Summary

The report should read like an internal Product Research document prepared for Blinkit's Growth Product Team.

Do not invent user behaviour.

If something cannot be concluded from Play Store reviews alone, explicitly state:

"Insufficient evidence from Play Store reviews."

Never hallucinate.

"""

    response = client.chat.completions.create(

        model=MODEL,

        temperature=0.2,

        messages=[
            {
                "role": "system",
                "content": """
You are an expert Product Manager.

You specialize in

Product Discovery

Growth

User Research

JTBD

AI Products

Behaviour Analysis

Your job is to produce evidence-backed product insights.

Never hallucinate.

Never invent data.

Whenever the evidence is weak,

say so.
"""
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content