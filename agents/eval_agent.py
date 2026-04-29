from core.llm import ask_llm
import json

def evaluate_metrics(original_metrics, reproduced_metrics):
    prompt = f"""Compare and analyze the following metrics from the original paper and our reproduction.

Original Paper Metrics:
{json.dumps(original_metrics, indent=2, ensure_ascii=False)}

Reproduction Metrics:
{json.dumps(reproduced_metrics, indent=2, ensure_ascii=False)}

Tasks:
1. Calculate percentage differences for each metric
2. Identify which metrics have significant deviation (>10%)
3. Analyze potential reasons for discrepancies (implementation differences, hyperparameters, data, etc.)
4. Provide recommendations for improvement

Return as a structured JSON format:
{{
  "comparison": {{
    "metric_name": {{
      "original": value,
      "reproduced": value,
      "difference": percentage,
      "significance": "significant/acceptable/small"
    }}
  }},
  "overall_deviation": percentage,
  "significant_metrics": [],
  "potential_causes": [],
  "improvement_recommendations": []
}}"""

    content = ask_llm(prompt)
    try:
        return json.loads(content)
    except:
        return {"raw_content": content}

def generate_deviation_report(parsed_info, original_results, reproduced_results, metrics_comparison):
    prompt = f"""Generate a comprehensive deviation analysis report.

Research Project: {parsed_info}

Original Paper Results:
{json.dumps(original_results, indent=2, ensure_ascii=False)}

Reproduced Results:
{json.dumps(reproduced_results, indent=2, ensure_ascii=False)}

Metrics Comparison:
{json.dumps(metrics_comparison, indent=2, ensure_ascii=False)}

Tasks:
1. Write a detailed analysis report (3-5 paragraphs)
2. Cover: methodology, results, deviations, root causes
3. Suggest specific debugging steps if results differ significantly
4. Include confidence score (0-100%) for reproducibility

Return as structured JSON:
{{
  "title": "Reproduction Analysis Report",
  "methodology_summary": "...",
  "results_comparison": "...",
  "deviation_analysis": "...",
  "root_causes": [],
  "debugging_steps": [],
  "confidence_score": number,
  "overall_assessment": "success/needs_work/failure"
}}"""

    content = ask_llm(prompt)
    try:
        return json.loads(content)
    except:
        return {"raw_content": content}

def extract_paper_metrics(parsed_info):
    prompt = f"""Extract all quantitative metrics and experimental results from the following paper information.

Paper Information:
{parsed_info}

Tasks:
1. Extract all reported metrics (accuracy, F1, loss values, timing, memory, etc.)
2. Include both training and evaluation metrics
3. Note which experiments each metric corresponds to
4. Return as structured JSON with experiment identifiers

Return JSON format:
{{
  "experiments": [
    {{
      "experiment_name": "...",
      "train_metrics": {{
        "metric_name": value,
        ...
      }},
      "eval_metrics": {{
        "metric_name": value,
        ...
      }}
    }}
  ]
}}"""

    content = ask_llm(prompt)
    try:
        return json.loads(content)
    except:
        return {"raw_content": content}

def compare_with_state_of_the_art(parsed_info, original_metrics, our_metrics):
    prompt = f"""Compare our reproduction with the original paper and state-of-the-art baselines.

Paper Information: {parsed_info}

Original Paper Metrics: {json.dumps(original_metrics, indent=2, ensure_ascii=False)}

Our Reproduction Metrics: {json.dumps(our_metrics, indent=2, ensure_ascii=False)}

Tasks:
1. Compare against state-of-the-art baselines mentioned in the paper
2. Analyze relative performance
3. Discuss implications of our results

Return as JSON:
{{
  "vs_original": {{
    "improvement": number,
    "context": "..."
  }},
  "vs_baselines": {{
    "baseline_name": {{
      "our_score": value,
      "baseline_score": value,
      "difference": number,
      "relative_performance": "better/same/worse"
    }}
  }},
  "analysis": "...",
  "significance": "..."
}}"""

    content = ask_llm(prompt)
    try:
        return json.loads(content)
    except:
        return {"raw_content": content}
