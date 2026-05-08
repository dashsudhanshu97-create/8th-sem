import json

def get_html():
    css = """
        .long-ans p { margin-bottom: 12px; font-size: 1.05rem; color: #cbd5e1; text-align: justify; }
        .long-ans h4 { color: #38bdf8; font-size: 1.2rem; margin-top: 25px; margin-bottom: 12px; border-bottom: 1px dashed rgba(56,189,248,0.3); padding-bottom: 6px; font-family: 'Outfit', sans-serif; }
        .long-ans ul { margin-bottom: 20px; padding-left: 25px; }
        .long-ans li { margin-bottom: 12px; color: #94a3b8; font-size: 1.05rem; line-height: 1.6; }
        .long-ans li strong { color: #e2e8f0; font-weight: 600; }
        .long-ans .highlight-box { background: rgba(52, 211, 153, 0.1); border-left: 4px solid #34d399; padding: 15px; border-radius: 4px; margin: 20px 0; }
        .long-ans .highlight-box p { margin: 0; color: #a7f3d0; font-size: 0.95rem; }
    """

    content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cyber Law & Intellectual Property - Ultimate Guide</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Outfit:wght@500;700&display=swap" rel="stylesheet">
    <style>
        :root { --bg-gradient-start: #0f172a; --bg-gradient-end: #1e1e3f; --accent-glow: #38bdf8; --highlight: #c084fc; --green: #34d399; --red: #f87171; }
        body { font-family: 'Inter', sans-serif; background: linear-gradient(135deg, var(--bg-gradient-start), var(--bg-gradient-end)) fixed; color: #e2e8f0; margin: 0; padding: 40px 20px; display: flex; justify-content: center; line-height: 1.6; }
        .container { max-width: 1000px; width: 100%; }
        h1 { font-family: 'Outfit'; font-size: 3rem; text-align: center; margin-bottom: 10px; background: -webkit-linear-gradient(right, var(--accent-glow), var(--highlight)); -webkit-background-clip: text; -webkit-text-fill-color: transparent; }
        .subtitle { text-align: center; color: #94a3b8; margin-bottom: 40px; font-size: 1.2rem; }
        .questions-card { background: rgba(15, 23, 42, 0.8); backdrop-filter: blur(20px); border: 1px solid rgba(56, 189, 248, 0.4); border-radius: 20px; padding: 40px; box-shadow: 0 10px 50px rgba(0,0,0,0.5); }
        .q-unit-section { margin-bottom: 40px; }
        .q-unit-header { color: var(--accent-glow); font-family: 'Outfit'; font-size: 1.8rem; border-bottom: 2px solid rgba(56,189,248,0.3); padding-bottom: 10px; margin-bottom: 20px; }
        .q-item { background: rgba(0,0,0,0.3); border-radius: 12px; padding: 20px; margin-bottom: 20px; border-left: 4px solid var(--highlight); transition: all 0.3s ease; }
        .q-item:hover { transform: translateX(5px); background: rgba(0,0,0,0.5); border-color: var(--accent-glow); }
        .q-text { font-size: 1.25rem; color: #fff; font-weight: 600; margin-bottom: 0; display: flex; align-items: flex-start; gap: 15px; cursor: pointer; position: relative; padding-right: 40px; user-select: none; }
        .q-text::after { content: '+'; position: absolute; right: 10px; top: 0; font-size: 2rem; color: var(--accent-glow); transition: transform 0.3s ease; }
        .q-item.active .q-text::after { content: '−'; transform: rotate(180deg); }
        .q-badge { background: linear-gradient(135deg, #ef4444, #991b1b); color: white; padding: 4px 10px; border-radius: 6px; font-size: 0.8rem; font-weight: 800; flex-shrink: 0; margin-top: 4px; box-shadow: 0 2px 10px rgba(239,68,68,0.3); }
        .s-badge { background: linear-gradient(135deg, #3b82f6, #1d4ed8); color: white; padding: 4px 10px; border-radius: 6px; font-size: 0.8rem; font-weight: 800; flex-shrink: 0; margin-top: 4px; box-shadow: 0 2px 10px rgba(59,130,246,0.3); }
        .q-ans { max-height: 0; opacity: 0; overflow: hidden; transition: all 0.5s ease; }
        .q-item.active .q-ans { max-height: 5000px; opacity: 1; margin-top: 20px; }
        .q-ans-inner { padding: 10px 10px 10px 45px; }
        @media(max-width: 768px) { .q-ans-inner { padding-left: 0; } .q-text { font-size: 1.1rem; } }
""" + css + """    </style>
</head>
<body>
    <div class="container">
        <h1>Ultimate Exam Mastery: Cyber Law & IPR</h1>
        <p class="subtitle">100% Syllabus Coverage + PYQs (Long-Form Answers for 8-Mark/16-Mark Questions)</p>
        <div class="questions-card">
"""
    return content

html = get_html()
with open('/home/amrit/Documents/work/cyberLaw/index.html', 'w') as f:
    f.write(html)
