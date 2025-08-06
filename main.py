import tkinter as tk
from tkinter import scrolledtext

def analyze_email()
    email_text = text_area.get(1.0, tk.END).lower()
    score = 0
    analysis_details = 

    urgency_keywords = ['urgent', 'important', 'action required', 'immediate', 'verify', 'account suspended', 'password expires']
    generic_greetings = ['dear customer', 'dear user', 'dear account holder', 'greetings,']
    suspicious_phrases = ['click the link below', 'your account has been compromised', 'unusual sign-in', 'confirm your identity', 'update your payment']
    financial_triggers = ['invoice', 'payment', 'refund', 'credit card', 'bank account', 'unauthorized transaction']

    for keyword in urgency_keywords
        if keyword in email_text
            score += 15
            analysis_details += f- Found urgency keyword '{keyword}'n

    for phrase in generic_greetings
        if email_text.strip().startswith(phrase)
            score += 20
            analysis_details += f- Found generic greeting '{phrase}'n

    for phrase in suspicious_phrases
        if phrase in email_text
            score += 10
            analysis_details += f- Found suspicious phrase '{phrase}'n
    
    for trigger in financial_triggers
        if trigger in email_text
            score += 10
            analysis_details += f- Found financial trigger '{trigger}'n

    if 'http' in email_text or 'https' in email_text
        score += 5
        analysis_details += - Found a URL linkn

    if score == 0
        result = 🟢 Likely Safe
        details = No common phishing indicators were found.
    elif score  30
        result = 🟡 Suspicious
        details = This email has some characteristics of a phishing attempt. Proceed with caution.nn + analysis_details
    else
        result = 🔴 High-Risk Phishing Attempt
        details = This email is very likely a phishing attempt. Do not click any links or provide information.nn + analysis_details

    result_label.config(text=result, fg=get_color_for_result(result))
    details_text.config(state=tk.NORMAL)
    details_text.delete(1.0, tk.END)
    details_text.insert(tk.END, details)
    details_text.config(state=tk.DISABLED)

def get_color_for_result(result)
    if Safe in result
        return green
    elif Suspicious in result
        return orange
    else
        return red

def clear_text()
    text_area.delete(1.0, tk.END)
    result_label.config(text=)
    details_text.config(state=tk.NORMAL)
    details_text.delete(1.0, tk.END)
    details_text.config(state=tk.DISABLED)

root = tk.Tk()
root.title(Heuristic Email Analyzer)
root.geometry(600x700)
root.configure(bg='#2e2e2e')

main_frame = tk.Frame(root, bg='#2e2e2e', padx=20, pady=20)
main_frame.pack(expand=True, fill=tk.BOTH)

title_label = tk.Label(main_frame, text=Paste Email Content Below, font=(Helvetica, 16, bold), fg='white', bg='#2e2e2e')
title_label.pack(pady=(0, 10))

text_area = scrolledtext.ScrolledText(main_frame, wrap=tk.WORD, height=15, width=70, bg='#404040', fg='white', insertbackground='white', relief=tk.FLAT, font=(Helvetica, 11))
text_area.pack(pady=5)

button_frame = tk.Frame(main_frame, bg='#2e2e2e')
button_frame.pack(pady=10)

analyze_button = tk.Button(button_frame, text=Analyze Email, command=analyze_email, font=(Helvetica, 12, bold), bg='#4a90e2', fg='white', relief=tk.FLAT, padx=10, pady=5)
analyze_button.pack(side=tk.LEFT, padx=10)

clear_button = tk.Button(button_frame, text=Clear, command=clear_text, font=(Helvetica, 12), bg='#555555', fg='white', relief=tk.FLAT, padx=10, pady=5)
clear_button.pack(side=tk.LEFT, padx=10)

result_label = tk.Label(main_frame, text=, font=(Helvetica, 18, bold), bg='#2e2e2e')
result_label.pack(pady=(20, 10))

details_text = scrolledtext.ScrolledText(main_frame, wrap=tk.WORD, height=10, width=70, bg='#404040', fg='#cccccc', relief=tk.FLAT, font=(Helvetica, 10))
details_text.pack(pady=5)
details_text.config(state=tk.DISABLED)

root.mainloop()
