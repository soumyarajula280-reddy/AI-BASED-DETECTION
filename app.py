from flask import Flask, render_template, request
from deep_translator import GoogleTranslator

app = Flask(__name__)
app = app  # Vercel deployment కోసం

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        # Retrieve target language configuration along with submitted features
        target_lang = request.form.get('language', 'en')
        email = request.form.get('email', 'N/A')
        sleep = request.form.get('sleep_hours', '0')
        activity = request.form.get('physical_activity', '0')
        work = request.form.get('work_hours', '0')
        screen = request.form.get('screen_time', '0')
        
        try:
            w_hours = float(work)
            s_hours = float(sleep)
            sc_time = float(screen)
        except:
            w_hours, s_hours, sc_time = 8.0, 7.0, 4.0

        # Core Burnout Metrics Engine Evaluation
        if w_hours > 10 or sc_time > 8 or s_hours < 5:
            burnout_level = "High Risk 🔥"
            reason_text = f"Your daily work hours ({w_hours} hours) and screen time ({sc_time} hours) are high compared to your sleep cycle ({s_hours} hours), which scales up cumulative physical fatigue."
            suggestions_text = "Strictly cap work blocks at 8 hours, practice a digital detox before bed, and guarantee 7-8 hours of continuous sleep."
        elif w_hours > 8 or sc_time > 6 or s_hours < 6:
            burnout_level = "Medium Risk ⚠️"
            reason_text = f"Your working schedule ({w_hours} hours) and screen exposure are stretching past healthy boundaries. Cumulative physical fatigue is building up due to reduced sleep recovery."
            # ఇక్కడ స్పెల్లింగ్ మార్చబడింది (suggestions_text అని సరిచేసాము)
            suggestions_text = "Delegate non-essential operational tasks, practice screen management rules, and prioritize restorative sleep cycles."
        else:
            burnout_level = "Low Risk ✅"
            reason_text = f"Your current routine is balanced with standard work hours ({w_hours} hours) and sufficient baseline rest cycles."
            suggestions_text = "Maintain this excellent operational boundary. Continue tracking your stress variations and protect your personal space."

        # Template String Structures (English Baseline Labels)
        labels = {
            "title": "Prediction Result Summary",
            "level": "Burnout Level",
            "reason": "Main Reasons",
            "sug": "Suggestions",
            "feat": "Input Feature Reference Check",
            "mail_lbl": "Email Address",
            "sleep_lbl": "Sleep Hours",
            "activity_lbl": "Physical Activity",
            "work_lbl": "Work Hours",
            "screen_lbl": "Screen Time",
            "unit": "hours",
            "btn": "Back"
        }

        # Dynamic Engine translation mapping process
        if target_lang != 'en':
            try:
                burnout_level = GoogleTranslator(source='en', target=target_lang).translate(burnout_level)
                reason_text = GoogleTranslator(source='en', target=target_lang).translate(reason_text)
                suggestions_text = GoogleTranslator(source='en', target=target_lang).translate(suggestions_text)
                
                for key in labels:
                    labels[key] = GoogleTranslator(source='en', target=target_lang).translate(labels[key])
            except:
                pass 

        return render_template('result.html', 
                               burnout=burnout_level, 
                               reason=reason_text, 
                               suggestions=suggestions_text,
                               email_val=email, sleep_val=sleep, activity_val=activity, work_val=work, screen_val=screen,
                               lbl=labels)
                               
    except Exception as e:
        return f"Error: {str(e)}", 500

if __name__ == '__main__':
    app.run(debug=True)
    app=app