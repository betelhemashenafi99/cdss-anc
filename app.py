from flask import Flask, render_template, request

app = Flask(__name__)

def safe_int(value, default=0):
    try:
        return int(value)
    except:
        return default

def safe_float(value, default=0.0):
    try:
        return float(value)
    except:
        return default


def add_risk(risks, name, recommendation):
    risks.append({
        "risk": name,
        "recommendation": recommendation
    })


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/submit', methods=['POST'])
def submit():

    risks = []

    age = safe_int(request.form.get('age'))

    bp_sys = safe_int(request.form.get('bp_sys'))
    bp_dia = safe_int(request.form.get('bp_dia'))

    gravidity = safe_int(request.form.get('gravidity'))
    parity = safe_int(request.form.get('parity'))
    abortion = safe_int(request.form.get('abortion'))

    pulse = safe_int(request.form.get('pulse'))
    temp = safe_float(request.form.get('temp'))

    height = safe_float(request.form.get('height'))
    fundal = safe_float(request.form.get('fundal'))
    fhr = safe_int(request.form.get('fhr'))

    hb = safe_float(request.form.get('hb'))

    protein = safe_int(request.form.get('protein'))
    glucose = safe_int(request.form.get('glucose'))
    sugar = safe_float(request.form.get('sugar'))

    rh = safe_int(request.form.get('rh'))
    hiv = safe_int(request.form.get('hiv'))
    syphilis = safe_int(request.form.get('syphilis'))
    hbsag = safe_int(request.form.get('hbsag'))

    csection = safe_int(request.form.get('csection'))
    history_htn = safe_int(request.form.get('history_htn'))
    history_dm = safe_int(request.form.get('history_dm'))
    pph = safe_int(request.form.get('pph'))
    aph = safe_int(request.form.get('aph'))
    iufd = safe_int(request.form.get('iufd'))
    preterm = safe_int(request.form.get('preterm'))
    lbw = safe_int(request.form.get('lbw'))
    asthma = safe_int(request.form.get('asthma'))
    anemia_history = safe_int(request.form.get('anemia_history'))
    cardiac = safe_int(request.form.get('cardiac'))
    epilepsy = safe_int(request.form.get('epilepsy'))
    surgery = safe_int(request.form.get('surgery'))
    scar = safe_int(request.form.get('scar'))
    substance = safe_int(request.form.get('substance'))

    bleeding = safe_int(request.form.get('bleeding'))
    headache = safe_int(request.form.get('headache'))
    vision = safe_int(request.form.get('vision'))
    swelling = safe_int(request.form.get('swelling'))
    movement = safe_int(request.form.get('movement'))
    convulsion = safe_int(request.form.get('convulsion'))
    abdominal_pain = safe_int(request.form.get('abdominal_pain'))
    fluid_leak = safe_int(request.form.get('fluid_leak'))

    

    if age < 18:
        add_risk(risks,
                 "High-risk pregnancy due to adolescent age (<18 years)",
                 "Monitor BP closely, Nutritional counseling, CPD assessment, Social support, Consider referral for better care.")
    elif age > 35:
        add_risk(risks,
                 "High-risk pregnancy due to advanced maternal age",
                 "GDM screening, Consider referral for better care.")

    if bp_sys < 90 or bp_dia < 60:
        add_risk(risks, "Hypotension",
                 "Encourage fluids, assess for anemia, monitor symptoms (dizziness, fainting), repeat BP")

    elif (140 <= bp_sys <= 159) or (90 <= bp_dia <= 109):
        add_risk(risks, "Pregnancy Induced Hypertension",
                 "Check for preeclampsia severity features, Frequent BP monitoring, urine protein testing, Liver function test, Renal Function test, fetal growth monitoring, consider referral depending on symptoms")

    elif bp_sys >= 160 or bp_dia >= 110:
        add_risk(risks, "Severe Preeclampsia",
                 "Manage for severe preeclampsia, Immediate referral")

    if pulse < 60:
        add_risk(risks, "Bradycardia",
                 "Recheck pulse, assess symptoms (dizziness, fainting)")
    elif pulse > 100:
        add_risk(risks, "Tachycardia",
                 "Check temperature, Hb level, hydration status, and monitor closely")

    if temp < 36.5:
        add_risk(risks, "Hypothermia",
                 "Recheck measurement, keep patient warm, assess general condition, and evaluate if persistent")
    elif temp > 37.5:
        add_risk(risks, "Fever",
                 "Investigate Causes, Start treatment and consider referral")

    if height < 150:
        add_risk(risks, "Short stature",
                 "Risk for CPD, Obstructed Labour")

    if fhr < 110:
        add_risk(risks, "Fetal bradycardia",
                 "Urgent assessment of fetal wellbeing, repeat measurement, and immediate referral")
    elif fhr > 160:
        add_risk(risks, "Fetal tachycardia",
                 "Assess for maternal fever or infection, monitor closely, repeat FHR, and consider referral")

    if hb < 11:
        add_risk(risks, "Anemia",
                 "Iron and folate supplementation, nutritional counseling, deworming if indicated, repeat Hb monitoring, and consider referral if severe")

    if protein == 1:
        add_risk(risks, "Proteinuria",
                 "Assess BP, evaluate for preeclampsia, monitor closely, and consider referral")
    elif protein >= 2:
        add_risk(risks, "Proteinuria (significant)",
                 "Assess BP, evaluate for preeclampsia, urgent evaluation and referral")

    if glucose == 1:
        add_risk(risks, "Glycosuria",
                 "Perform blood glucose testing, assess for gestational diabetes, and monitor closely")
    elif glucose >= 2:
        add_risk(risks, "Glycosuria (significant)",
                 "Confirm with repeat testing, provide dietary counseling, monitor glucose, and refer for specialized care if needed")

    if rh == 1:
        add_risk(risks, "Rh incompatibility risk",
                 "Counsel mother, monitor pregnancy closely, administer Anti-D as per protocol")

    if hiv == 1:
        add_risk(risks, "HIV infection",
                 "Initiate/continue ART, PMTCT services, regular follow-up")

    if syphilis == 1:
        add_risk(risks, "Syphilis infection",
                 "Start appropriate antibiotic treatment, treat partner, and follow-up testing")

    if hbsag == 1:
        add_risk(risks, "Hepatitis B infection",
                 "Counsel mother, ensure newborn receives hepatitis B vaccine and HBIG immediately after birth")

    if csection == 1:
        add_risk(risks, "Previous C-section",
                 "Assess for VBAC eligibility, monitor for scar complications, and refer to a higher facility")

    if history_htn == 1:
        add_risk(risks, "History of hypertensive disorders",
                 "Monitor BP closely, early detection of preeclampsia, frequent ANC visits, and consider referral")

    if history_dm == 1:
        add_risk(risks, "Pre-existing diabetes",
                 "Glucose monitoring, dietary counseling, fetal growth monitoring, and refer for specialized care")

    if pph == 1:
        add_risk(risks, "Previous PPH",
                 "Prepare for PPH prevention (active management of third stage), ensure facility delivery, and arrange blood if needed")

    if aph == 1:
        add_risk(risks, "Previous APH",
                 "Monitor for bleeding, perform ultrasound, and plan hospital delivery and referral")

    if iufd == 1:
        add_risk(risks, "Bad obstetric history",
                 "Close fetal monitoring, frequent ANC visits, ultrasound follow-up, and consider referral")

    if preterm == 1:
        add_risk(risks, "Previous preterm birth",
                 "Monitor for signs of preterm labor, increase ANC visits, provide counseling, and consider referral")

    if lbw == 1:
        add_risk(risks, "Previous LBW baby",
                 "Nutritional counseling, monitor fetal growth closely, assess maternal health, and increase ANC follow-up")

    if asthma == 1:
        add_risk(risks, "Asthma",
                 "Assess severity, ensure medication adherence, monitor respiratory status, and follow-up regularly, refer for specialized care")

    if anemia_history == 1:
        add_risk(risks, "History of anemia",
                 "Check Hb early, iron/folate supplementation, nutritional counseling, and monitor closely")

    if cardiac == 1:
        add_risk(risks, "Heart disease",
                 "Multidisciplinary care, limit physical stress, close monitoring, and plan hospital delivery and refer")

    if epilepsy == 1:
        add_risk(risks, "Epilepsy",
                 "Review medications, ensure seizure control, folic acid supplementation, and refer for specialized care")

    if surgery == 1:
        add_risk(risks, "Previous surgery",
                 "Assess type of surgery, monitor for complications, and plan delivery accordingly")

    if scar == 1:
        add_risk(risks, "Unexplained Scar",
                 "Assume uterine scar until proven otherwise, monitor closely, and plan hospital delivery and refer")

    if substance == 1:
        add_risk(risks, "Substance use",
                 "Provide counseling, assess dependency, monitor fetal growth, and consider referral for support services")

    if bleeding == 1:
        add_risk(risks, "Vaginal bleeding",
                 "Immediate referral to hospital, assess cause (placenta previa/abruption), urgent management")

    if headache == 1:
        add_risk(risks, "Severe headache",
                 "Check BP urgently, assess for preeclampsia, and refer immediately")

    if vision == 1:
        add_risk(risks, "Blurred vision",
                 "Urgent BP assessment, immediate referral")

    if swelling == 1:
        add_risk(risks, "Swelling of face/hands",
                 "Check BP and urine protein, monitor closely, consider referral")

    if movement == 1:
        add_risk(risks, "Reduced fetal movement",
                 "Urgent fetal assessment, refer immediately")

    if convulsion == 1:
        add_risk(risks, "Convulsions / loss of consciousness",
                 "Immediate emergency referral, urgent eclampsia management")

    if abdominal_pain == 1:
        add_risk(risks, "Severe abdominal pain",
                 "Assess urgently (abruption, uterine rupture), refer immediately")

    if fluid_leak == 1:
        add_risk(risks, "Leakage of fluid",
                 "Assess for rupture of membranes, refer for management")

    return render_template('result.html', risks=risks, age=age, mode="first")



@app.route('/submit_followup', methods=['POST'])
def submit_followup():

    followup = []

    bp_sys = safe_int(request.form.get('bp_sys'))
    bp_dia = safe_int(request.form.get('bp_dia'))
    pulse = safe_int(request.form.get('pulse'))
    temp = safe_float(request.form.get('temp'))
    fundal = safe_float(request.form.get('fundal'))
    fhr = safe_int(request.form.get('fhr'))
    movement = safe_int(request.form.get('movement'))
    hb = safe_float(request.form.get('hb'))
    sugar = safe_float(request.form.get('sugar'))
    danger = safe_int(request.form.get('danger'))

    if bp_sys < 90 or bp_dia < 60:
        followup.append("Encourage fluids, repeat BP monitoring")

    elif (140 <= bp_sys <= 159) or (90 <= bp_dia <= 109):
        followup.append("Frequent BP monitoring + preeclampsia screening")

    elif bp_sys >= 160 or bp_dia >= 110:
        followup.append("🚨 Immediate referral")

    if pulse < 60 or pulse > 100:
        followup.append("Recheck pulse and assess symptoms")

    if temp < 36.5 or temp > 37.5:
        followup.append("Investigate temperature abnormality")

    if fhr < 110 or fhr > 160:
        followup.append("Urgent fetal assessment")

    if movement == 1:
        followup.append("Reduced fetal movement → immediate assessment")

    if hb < 11:
        followup.append("Iron/folate therapy + 2–4 week review")

    if sugar > 140:
        followup.append("GDM monitoring + dietary counseling")

    if danger == 1:
        followup.append("🚨 Immediate hospital referral")

    return render_template("result.html",
                           followup=followup,
                           mode="followup")


if __name__ == '__main__':
    app.run(debug=True)