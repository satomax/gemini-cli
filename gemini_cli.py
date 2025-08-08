python#!/usr/bin/env python3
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
model = genai.GenerativeModel('gemini-2.5-pro') 
 
if len(sys.argv) > 1: 
    question = sys.argv[1] 
    response = model.generate_content(question) 
    print(response.text) 
else: 
    print("Please provide a question") 
