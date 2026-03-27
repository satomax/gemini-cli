#!/usr/bin/env python3
"""
Simple Gemini CLI Tool
Gemini CLIツール - Cursor開発環境用
"""

import google.generativeai as genai
import os
import sys

api_key = os.getenv('GOOGLE_API_KEY')
if not api_key:
    print("API key not found")
    sys.exit(1)

genai.configure(api_key=api_key)

def check_billing_status():
    """Gemini APIへのアクセスを試みて課金状態を確認する"""
    try:
        model = genai.GenerativeModel('gemini-2.5-pro')
        response = model.generate_content("ping")
        print("課金状態: 有効（APIへのアクセスが確認できました）")
        return True
    except Exception as e:
        error_msg = str(e).lower()
        if "billing" in error_msg or "quota" in error_msg or "payment" in error_msg:
            print(f"課金状態: 無効または未設定\n詳細: {e}")
        else:
            print(f"課金状態: 確認できませんでした\n詳細: {e}")
        return False

if len(sys.argv) > 1:
    if sys.argv[1] == "--check-billing":
        check_billing_status()
    else:
        model = genai.GenerativeModel('gemini-2.5-pro')
        question = sys.argv[1]
        response = model.generate_content(question)
        print(response.text)
else:
    print("Please provide a question")
