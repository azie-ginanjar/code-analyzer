import os
import requests
import datetime
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    load_dotenv()
    
    github_token = os.environ.get("GITHUB_TOKEN")
    gemini_api_key = os.environ.get("GEMINI_API_KEY")
    
    if not github_token:
        print("Error: GITHUB_TOKEN not found in environment.")
        return
        
    if not gemini_api_key:
        print("Error: GEMINI_API_KEY not found in environment.")
        return

    headers = {
        "Authorization": f"token {github_token}",
        "Accept": "application/vnd.github.v3+json"
    }
    
    print("Fetching user info...")
    try:
        user_resp = requests.get("https://api.github.com/user", headers=headers)
        user_resp.raise_for_status()
        user_data = user_resp.json()
        username = user_data["login"]
        print(f"Authenticated as: {username}")
    except requests.exceptions.RequestException as e:
        print(f"Error fetching user info: {e}")
        return

    # 7 days ago date
    seven_days_ago_date = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=7)).strftime("%Y-%m-%d")
    
    print(f"Searching for commits by {username} since {seven_days_ago_date}...")
    search_headers = headers.copy()
    search_headers["Accept"] = "application/vnd.github.cloak-preview+json"
    
    try:
        search_url = f"https://api.github.com/search/commits?q=author:{username}+committer-date:>{seven_days_ago_date}&sort=committer-date&order=desc"
        search_resp = requests.get(search_url, headers=search_headers)
        search_resp.raise_for_status()
        search_data = search_resp.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching commits from Search API: {e}")
        return
        
    commits = search_data.get("items", [])
    print(f"Found {len(commits)} commits in the last 7 days.")
    
    diff_contents = []
    
    for i, item in enumerate(commits):
        sha = item["sha"]
        repo_name = item["repository"]["full_name"]
        
        try:
            diff_headers = headers.copy()
            diff_headers["Accept"] = "application/vnd.github.v3.diff"
            diff_url = f"https://api.github.com/repos/{repo_name}/commits/{sha}"
            
            diff_resp = requests.get(diff_url, headers=diff_headers)
            diff_resp.raise_for_status()
            diff_text = diff_resp.text
            
            commit_msg = item["commit"]["message"]
            diff_contents.append(f"Repository: {repo_name}\nCommit: {sha}\nMessage: {commit_msg}\nDiff:\n{diff_text}\n")
        except requests.exceptions.RequestException as e:
            print(f"Error fetching diff for {sha}: {e}")
            
    combined_diffs = "\n---\n".join(diff_contents)
    
    print("Initializing Google GenAI and analyzing commits...")
    try:
        client = genai.Client(api_key=gemini_api_key)
        
        system_instruction = (
            "You are an autonomous Staff Data Engineer and a Staff Software Engineer. "
            "Your task is to analyze the provided git commit diffs from the past 7 days. "
            "IMPORTANT: The commits provided may span ACROSS MULTIPLE REPOSITORIES. "
            "Your report title and Executive Summary MUST explicitly mention and summarize ALL the repositories found in the input, not just one. "
            "Furthermore, you must analyze and report on EACH individual commit provided in the input separately. "
            "For each commit, provide a deep architectural analysis, evaluating the code quality, "
            "identifying potential bugs, and commenting on best practices. "
            "CRUCIAL: You MUST quantify the code quality. Instead of just an explanation, provide a quantitative rating on a scale of 1 to 10 for key metrics (e.g., Maintainability, Security, Testability, Architecture) in a table for each commit. "
            "Additionally, for EACH commit, you must provide a detailed granular mathematical breakdown of developer hours spent. "
            "Do NOT just provide a single total number for a commit. Instead, break down the hours by specific task categories (e.g., Scaffolding, Domain Modeling, API Layer, Testing) within that commit in a table. "
            "Output the entire response as a fully formatted Markdown report. "
            "Format the report beautifully, including sections for Executive Summary (covering ALL repos), Individual Commit Analysis (listing the repo, commit hash, architectural analysis, quantified code quality table, and its detailed task-level hour breakdown table), and Overall Code Quality Assessment."
        )
        
        prompt = f"Please analyze the following {len(commits)} commits (which may belong to multiple repositories) and generate the report as instructed:\n\n{combined_diffs}"
        if not diff_contents:
             prompt = "No commits were found for the past 7 days. Please generate a report stating that no code was pushed, and estimate 0 hours."
             
        response = client.models.generate_content(
            model='gemini-flash-lite-latest',
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.2
            )
        )
        
        report_text = response.text
        
        with open("analysis_report.md", "w", encoding="utf-8") as f:
            f.write(report_text)
            
        print("Successfully generated analysis_report.md")
        
    except Exception as e:
        print(f"Error during AI analysis: {e}")

if __name__ == "__main__":
    main()
