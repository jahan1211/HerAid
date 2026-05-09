import 'dart:io';

void main() {
  File file = File('lib/main.dart');
  String content = file.readAsStringSync(encoding: const SystemEncoding());
  
  final replacements = {
    r"'2 min[\s\?\\·]+Voice[\s\?\\·]+'": "'2 min · Voice · آڈیو'",
    r"'3 min[\s\?\\·]+Video[\s\?\\·]+'": "'3 min · Video · ویڈیو'",
    r"'3 quick questions[\s\?\\·]+'": "'3 quick questions · جلدی سوالات'",
    r"'ACCOUNT[\s\?\\·]+'": "'ACCOUNT · اکاؤنٹ'",
    r"'Admin[\s\?\\·]+'": "'Admin · ایڈمن'",
    r"'AGE[\s\?\\·]+'": "'AGE · عمر'",
    r"'AI Chat[\s\?\\·]+'": "'AI Chat · اے آئی چیٹ'",
    r"'AI Guide[\s\?\\·]+'": "'AI Guide · رہنما'",
    r"'All[\s\?\\·]+'": "'All · سب'",
    r"'APP[\s\?\\·]+'": "'APP · ایپ'",
    r"'Ask anything[\s\?\\·]+'": "'Ask anything · کچھ بھی پوچھیں'",
    r"'BENEFICIARY NAME[\s\?\\·]+'": "'BENEFICIARY NAME · فائدہ اٹھانے والے کا نام'",
    r"'Best food sources[\s\?\\·]+'": "'Best food sources · بہترین غذائیں'",
    r"'Broadcasting emergency alert to nearby NGOs\.\.\.[\s\?\\·]+'": "'Broadcasting emergency alert to nearby NGOs... · قریبی این جی اوز کو الرٹ بھیجا جا رہا ہے'",
    r"'Chapters[\s\?\\·]+:'": "'Chapters · باب :'",
    r"'CHOOSE LANGUAGE[\s\?\\·]+'": "'CHOOSE LANGUAGE · زبان منتخب کریں'",
    r"'Cycle Day[\s\?\\·]+'": "'Cycle Day · دن'",
    r"'Danger Zone[\s\?\\·]+'": "'Danger Zone · خطرناک زون'",
    r"'DATA CONTROLS[\s\?\\·]+'": "'DATA CONTROLS · ڈیٹا کنٹرولز'",
    r"'Data Synced[\s\?\\·]+'": "'Data Synced · ڈیٹا سنک ہو گیا'",
    r"'Delete My Data[\s\?\\·]+'": "'Delete My Data · میرا ڈیٹا حذف کریں'",
    r"'Earned Badges[\s\?\\·]+'": "'Earned Badges · بیجز'",
    r"'Edit Profile[\s\?\\·]+'": "'Edit Profile · پروفائل میں ترمیم کریں'",
    r"'Education[\s\?\\·]+'": "'Education · تعلیم'",
    r"'EMERGENCY CONTACT[\s\?\\·]+'": "'EMERGENCY CONTACT · ہنگامی رابطہ'",
    r"'Emergency SOS[\s\?\\·]+'": "'Emergency SOS · ایمرجنسی ایس او ایس'",
    r"'Field Records[\s\?\\·]+'": "'Field Records · فیلڈ ریکارڈز'",
    r"'Field Worker[\s\?\\·]+'": "'Field Worker · فیلڈ ورکر'",
    r"'Find Clinic[\s\?\\·]+'": "'Find Clinic · کلینک تلاش کریں'",
    r"'FULL NAME[\s\?\\·]+'": "'FULL NAME · پورا نام'",
    r"'Good Morning[\s\?\\·]+'": "'Good Morning · صبح بخیر'",
    r"'HEALTH CONCERN[\s\?\\·]+'": "'HEALTH CONCERN · صحت کا مسئلہ'",
    r"'HerAid[\s\?\\·]+'": "'HerAid · ہر ایڈ'",
    r"'Hygiene tips[\s\?\\·]+'": "'Hygiene tips · صفائی کی تجاویز'",
    r"'Iron-rich Foods[\s\?\\·]+'": "'Iron-rich Foods · آئرن سے بھرپور غذائیں'",
    r"'Language[\s\?\\·]+'": "'Language · زبان'",
    r"'Learn[\s\?\\·]+'": "'Learn · سیکھیں'",
    r"'LEGAL[\s\?\\·]+'": "'LEGAL · قانونی'",
    r"'Listen in Urdu[\s\?\\·]+'": "'Listen in Urdu · اردو میں سنیں'",
    r"'Literacy[\s\?\\·]+:'": "'Literacy · خواندگی:'",
    r"'LITERACY LEVEL[\s\?\\·]+'": "'LITERACY LEVEL · خواندگی کی سطح'",
    r"'Location Access[\s\?\\·]+'": "'Location Access · مقام تک رسائی'",
    r"'Logout[\s\?\\·]+'": "'Logout · لاگ آؤٹ'",
    r"'Map[\s\?\\·]+'": "'Map · نقشہ'",
    r"'Module Usage[\s\?\\·]+'": "'Module Usage · ماڈیول کا استعمال'",
    r"'My Cycle[\s\?\\·]+'": "'My Cycle · میرا چکر'",
    r"'Nearby help[\s\?\\·]+'": "'Nearby help · قریبی مدد'",
    r"'NEW[\s\?\\·]+'": "'NEW · نیا'",
    r"'New Account[\s\?\\·]+'": "'New Account · نیا اکاؤنٹ'",
    r"'New user\? Create Account[\s\?\\·]+'": "'New user? Create Account · نیا اکاؤنٹ بنائیں'",
    r"'Next Period[\s\?\\·]+'": "'Next Period · اگلی ماہواری'",
    r"'NGO workers[\s\?\\·]+'": "'NGO workers · این جی او ورکرز'",
    r"'No smartphone\? SMS: 8500[\s\?\\·]+'": "'No smartphone? SMS: 8500 · سمارٹ فون نہیں؟ 8500 پر ایس ایم ایس کریں'",
    r"'OTP Login(\s*[\s\?\\·]+)?\s*OTP[\s\?\\·]+'": "'OTP Login · او ٹی پی لاگ ان'",
    r"'PHONE \(SMS alerts\)[\s\?\\·]+'": "'PHONE (SMS alerts) · فون'",
    r"'Phone[\s\?\\·]+'": "'Phone · فون نمبر'",
    r"'Please fill all fields[\s\?\\·]+'": "'Please fill all fields · براہ کرم تمام خانے پُر کریں'",
    r"'Privacy Policy[\s\?\\·]+'": "'Privacy Policy · رازداری کی پالیسی'",
    r"'Recent Activity[\s\?\\·]+'": "'Recent Activity · حالیہ سرگرمی'",
    r"'Recent Completions[\s\?\\·]+'": "'Recent Completions · حالیہ مکمل'",
    r"'Recommended[\s\?\\·]+'": "'Recommended · تجویز کردہ'",
    r"'Record Saved![\s\?\\·]+'": "'Record Saved! · ریکارڈ محفوظ ہو گیا!'",
    r"'Registered Users[\s\?\\·]+'": "'Registered Users · رجسٹرڈ صارفین'",
    r"'s Learning[\s\?\\·]+'": "'s Learning · سیکھنے کی پیشرفت'",
    r"'Safe[\s\?\\·]+'": "'Safe · محفوظ'",
    r"'Saheli AI[\s\?\\·]+'": "'Saheli AI · سہیلی اے آئی'",
    r"'Save Settings[\s\?\\·]+'": "'Save Settings · محفوظ کریں'",
    r"'Search clinics, NGOs[\s\?\\·]+'": "'Search clinics, NGOs · تلاش کریں'",
    r"'Send alert[\s\?\\·]+'": "'Send alert · الرٹ بھیجیں'",
    r"'Share with NGO[\s\?\\·]+'": "'Share with NGO · این جی او کے ساتھ شیئر کریں'",
    r"'Simple recipes[\s\?\\·]+'": "'Simple recipes · سادہ غذائیں'",
    r"'SOS Alert Delivered! Help is on the way\.[\s\?\\·]+'": "'SOS Alert Delivered! Help is on the way. · مدد راستے میں ہے'",
    r"'SOS Alerts[\s\?\\·]+'": "'SOS Alerts · ایس او ایس الرٹس'",
    r"'Start[\s\?\\·]+'": "'Start · شروع کریں'",
    r"'Steps[\s\?\\·]+:'": "'Steps · ہدایات:'",
    r"'SUPPORT[\s\?\\·]+'": "'SUPPORT · مدد'",
    r"'Tap to change photo[\s\?\\·]+'": "'Tap to change photo · تصویر تبدیل کرنے کے لیے تھپتھپائیں'",
    r"'Terms of Use[\s\?\\·]+'": "'Terms of Use · شرائط و ضوابط'",
    r"'TRANSCRIPT[\s\?\\·]+:'": "'TRANSCRIPT · نقل:'",
    r"'Village / Area[\s\?\\·]+'": "'Village / Area · گاؤں / علاقہ'",
    r"'VILLAGE / AREA[\s\?\\·]+'": "'VILLAGE / AREA · گاؤں / علاقہ'",
    r"'VILLAGE[\s\?\\·]+'": "'VILLAGE · گاؤں'",
    r"'VISIT PURPOSE[\s\?\\·]+'": "'VISIT PURPOSE · دورے کا مقصد'",
    r"'VOICE PREFERENCES[\s\?\\·]+'": "'VOICE PREFERENCES · آواز کی ترجیحات'",
    r"'Weekly Outreach[\s\?\\·]+'": "'Weekly Outreach · ہفتہ وار رسائی'",
    r"'Why iron matters[\s\?\\·]+'": "'Why iron matters · آئرن کیوں ضروری ہے'",
    r"'Why it matters[\s\?\\·]+:'": "'Why it matters · یہ کیوں ضروری ہے:'",
    r"Text\('[\?\\·]+[\s\n]*[\?\\·]+'": "Text('آج کیسا محسوس \\nکررہی ہیں?'",
    r"'Get Started[\s\?\\·]+'": "'Get Started · شروع کریں'",
    r"'Login[\s\?\\·]+ک\؟'": "'Login · لاگ ان'",
    r"'Login[\s\?\\·]+(?!گ)':": "'Login · لاگ ان'", // Basic fallback, actually let's use Login[\s\?\\·]+
  };

  replacements.forEach((key, value) {
    content = content.replaceAllMapped(RegExp(key), (match) => value);
  });
  
  // Specific problem children
  content = content.replaceAll(RegExp(r"'Login[\s\?\\·]+'"), "'Login · لاگ ان'");
  content = content.replaceAll(RegExp(r"'Login · لاگ ان کریں'"), "'Login · لاگ ان کریں'"); // If it overwrote, just fix.
  
  // English, ????
  content = content.replaceAll(RegExp(r"\['English', '\?\?\?\?'\]"), "['English', 'اردو']");
  
  // API error strings in gemini
  content = content.replaceAll(RegExp(r"return '[\?\\s]+';"), "return 'معذرت، کچھ غلط ہو گیا ہے۔';");
  content = content.replaceAll(RegExp(r"\?\?\?\? \?\? \?\?\?\?:"), "صارف کا پیغام:");

  file.writeAsStringSync(content);
}
