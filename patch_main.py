import os

file_path = "lib/main.dart"
with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Add ValueNotifiers for Global State
global_state_code = """
const kWhite    = Colors.white;

// Global State
final ValueNotifier<DateTime> cycleLastPeriod = ValueNotifier(DateTime.now().subtract(const Duration(days: 14)));
final ValueNotifier<int> cycleLengthDays = ValueNotifier(28);
"""
content = content.replace("const kWhite    = Colors.white;", global_state_code)


# 2. Update HomeScreen to use these notifiers
home_cycle_old = """                Container(
                  padding: const EdgeInsets.all(14),
                  decoration: BoxDecoration(color: kWhite.withOpacity(0.12), border: Border.all(color: kWhite.withOpacity(0.15)), borderRadius: BorderRadius.circular(16)),
                  child: Row(mainAxisAlignment: MainAxisAlignment.spaceAround, children: [
                    _cycleInfo('Cycle Day · دن', '14', '/ 28'),
                    Container(width: 1, height: 36, color: kWhite.withOpacity(0.3)),
                    _cycleInfo('Next Period · اگلی', '14', 'days'),
                    Container(
                      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
                      decoration: BoxDecoration(color: kRose, borderRadius: BorderRadius.circular(20)),
                      child: const Text('Fertile · زرخیز', style: TextStyle(color: kWhite, fontSize: 10, fontWeight: FontWeight.w700)),
                    ),
                  ]),
                ),"""

home_cycle_new = """                GestureDetector(
                  onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const CycleTrackerScreen())),
                  child: ValueListenableBuilder(
                    valueListenable: cycleLastPeriod,
                    builder: (context, lastPeriod, child) {
                      return ValueListenableBuilder(
                        valueListenable: cycleLengthDays,
                        builder: (context, cycleDays, child) {
                          int currentDay = DateTime.now().difference(lastPeriod).inDays + 1;
                          if (currentDay > cycleDays) currentDay = currentDay % cycleDays;
                          if (currentDay == 0) currentDay = 1;
                          int nextPeriodIn = cycleDays - currentDay + 1;
                          bool isFertile = currentDay >= 12 && currentDay <= 16;
                          
                          return Container(
                            padding: const EdgeInsets.all(14),
                            decoration: BoxDecoration(color: kWhite.withOpacity(0.12), border: Border.all(color: kWhite.withOpacity(0.15)), borderRadius: BorderRadius.circular(16)),
                            child: Row(mainAxisAlignment: MainAxisAlignment.spaceAround, children: [
                              _cycleInfo('Cycle Day · دن', '$currentDay', '/ $cycleDays'),
                              Container(width: 1, height: 36, color: kWhite.withOpacity(0.3)),
                              _cycleInfo('Next Period · اگلی', '$nextPeriodIn', 'days'),
                              Container(
                                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
                                decoration: BoxDecoration(color: isFertile ? kRose : const Color(0xFF6A9CC7), borderRadius: BorderRadius.circular(20)),
                                child: Text(isFertile ? 'Fertile · زرخیز' : 'Safe · محفوظ', style: const TextStyle(color: kWhite, fontSize: 10, fontWeight: FontWeight.w700)),
                              ),
                            ]),
                          );
                        }
                      );
                    }
                  ),
                ),"""
content = content.replace(home_cycle_old, home_cycle_new)

# Update MeScreen string for Cycle Settings
me_cycle_old = "_tile(Icons.calendar_month, 'Cycle Settings', 'چکر کی ترتیبات', '', 'Period dates, length')"
me_cycle_new = """GestureDetector(
                onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const CycleTrackerScreen())),
                child: _tile(Icons.calendar_month, 'Cycle Settings', 'چکر کی ترتیبات', '', 'Period dates, length'),
              )"""
content = content.replace(me_cycle_old, me_cycle_new)


# 3. Update LearnScreen iron food content
learn_iron_old = """      'imageAsset': 'assets/images/iron_foods.png',
      'content': 'Eating iron-rich foods is crucial during menstruation to replenish blood loss and prevent fatigue.\\n\\n• Spinach (Palak): High in iron and magnesium to reduce cramps.\\n• Meat (Gosht): Provides easily absorbable heme-iron to restore energy.\\n• Beans & Lentils (Daal): Excellent plant-based protein and iron to maintain overall health.\\n• Eggs (Anday): Packed with protein, iron, and essential vitamins to balance hormones and keep you full.'"""

learn_iron_new = """      'imageAsset': 'assets/images/spinach.png',
      'stepImages': [
        'assets/images/spinach.png',
        'assets/images/meat.png',
        'assets/images/lentils.png',
        'assets/images/eggs.png',
        'assets/images/pomegranate.png',
        'assets/images/dates.png',
        'assets/images/liver.png',
        'assets/images/jaggery.png'
      ],
      'content': 'Eating iron-rich foods is crucial during menstruation to replenish blood loss and prevent fatigue.\\n\\n• Spinach (Palak): High in iron and magnesium to reduce cramps.\\n• Meat (Gosht): Provides easily absorbable heme-iron to restore energy.\\n• Beans & Lentils (Daal): Excellent plant-based protein and iron to maintain overall health.\\n• Eggs (Anday): Packed with protein, iron, and essential vitamins to balance hormones and keep you full.\\n• Pomegranate (Anaar): Increases blood flow and boosts immunity during periods.\\n• Dates (Khajoor): Sweet energy booster packed with natural iron and fiber.\\n• Liver (Kaleji): A powerhouse of iron, helping you recover from blood loss quickly.\\n• Jaggery (Gur): A traditional sweet remedy to reduce cramps and replenish iron lost.'"""
content = content.replace(learn_iron_old, learn_iron_new)

# Same for second occurrence in LearnScreen list
learn_iron_old2 = """          'imageAsset': 'assets/images/iron_foods.png',
          'content': 'Eating iron-rich foods is crucial during menstruation to replenish blood loss and prevent fatigue.\\n\\n• Spinach (Palak): High in iron and magnesium to reduce cramps.\\n• Meat (Gosht): Provides easily absorbable heme-iron to restore energy.\\n• Beans & Lentils (Daal): Excellent plant-based protein and iron to maintain overall health.\\n• Eggs (Anday): Packed with protein, iron, and essential vitamins to balance hormones and keep you full.'"""

learn_iron_new2 = """          'imageAsset': 'assets/images/spinach.png',
          'stepImages': [
            'assets/images/spinach.png',
            'assets/images/meat.png',
            'assets/images/lentils.png',
            'assets/images/eggs.png',
            'assets/images/pomegranate.png',
            'assets/images/dates.png',
            'assets/images/liver.png',
            'assets/images/jaggery.png'
          ],
          'content': 'Eating iron-rich foods is crucial during menstruation to replenish blood loss and prevent fatigue.\\n\\n• Spinach (Palak): High in iron and magnesium to reduce cramps.\\n• Meat (Gosht): Provides easily absorbable heme-iron to restore energy.\\n• Beans & Lentils (Daal): Excellent plant-based protein and iron to maintain overall health.\\n• Eggs (Anday): Packed with protein, iron, and essential vitamins to balance hormones and keep you full.\\n• Pomegranate (Anaar): Increases blood flow and boosts immunity during periods.\\n• Dates (Khajoor): Sweet energy booster packed with natural iron and fiber.\\n• Liver (Kaleji): A powerhouse of iron, helping you recover from blood loss quickly.\\n• Jaggery (Gur): A traditional sweet remedy to reduce cramps and replenish iron lost.'"""
content = content.replace(learn_iron_old2, learn_iron_new2)

# Update ArticleDetailScreen to accept stepImages
detail_constructor_old = """  final String categoryBadge;
  final bool hasAudio;

  const ArticleDetailScreen({super.key, required this.titleEn, required this.titleUr, required this.content, required this.iconColor, required this.bg, required this.icon, this.imageAsset, this.categoryBadge = 'HYGIENE', this.hasAudio = true});"""
detail_constructor_new = """  final String categoryBadge;
  final bool hasAudio;
  final List<String>? stepImages;

  const ArticleDetailScreen({super.key, required this.titleEn, required this.titleUr, required this.content, required this.iconColor, required this.bg, required this.icon, this.imageAsset, this.categoryBadge = 'HYGIENE', this.hasAudio = true, this.stepImages});"""
content = content.replace(detail_constructor_old, detail_constructor_new)

# Render step images in ArticleDetailScreen
detail_steps_old = """                      child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Container(
                          width: 28, height: 28, margin: const EdgeInsets.only(top: 2),
                          decoration: const BoxDecoration(color: kRose, shape: BoxShape.circle),
                          child: Center(child: Text('${e.key + 1}', style: const TextStyle(color: kWhite, fontSize: 12, fontWeight: FontWeight.w800))),
                        ),
                        const SizedBox(width: 16),
                        Expanded(child: Text(e.value.trim(), style: const TextStyle(fontSize: 14, height: 1.5, color: kInk))),
                      ]),"""
detail_steps_new = """                      child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        if (stepImages == null || stepImages!.length <= e.key)
                          Container(
                            width: 28, height: 28, margin: const EdgeInsets.only(top: 2),
                            decoration: const BoxDecoration(color: kRose, shape: BoxShape.circle),
                            child: Center(child: Text('${e.key + 1}', style: const TextStyle(color: kWhite, fontSize: 12, fontWeight: FontWeight.w800))),
                          )
                        else
                          ClipRRect(borderRadius: BorderRadius.circular(10), child: Image.asset(stepImages![e.key], width: 60, height: 60, fit: BoxFit.cover)),
                        const SizedBox(width: 16),
                        Expanded(child: Text(e.value.trim(), style: const TextStyle(fontSize: 14, height: 1.5, color: kInk))),
                      ]),"""
content = content.replace(detail_steps_old, detail_steps_new)

# Fix ArticleDetailScreen call parameter passing in LearnScreen
content = content.replace(
    "builder: (_) => ArticleDetailScreen(titleEn: titleEn, titleUr: titleUr, content: list[i]['content'], iconColor: list[i]['c'], bg: list[i]['bg'], icon: list[i]['icon'], imageAsset: list[i]['imageAsset'])",
    "builder: (_) => ArticleDetailScreen(titleEn: titleEn, titleUr: titleUr, content: list[i]['content'], iconColor: list[i]['c'], bg: list[i]['bg'], icon: list[i]['icon'], imageAsset: list[i]['imageAsset'], stepImages: list[i]['stepImages'])"
)


# 4. Modify QuizScreen to be dynamic
quiz_screen_old_state = """class _QuizScreenState extends State<QuizScreen> {
  int _current = 1;
  int _selectedOption = -1;
  bool _answered = false;

  void _submitAnswer() {"""
quiz_screen_new_state = """class _QuizScreenState extends State<QuizScreen> {
  int _current = 1;
  int _selectedOption = -1;
  bool _answered = false;
  
  final List<Map<String, dynamic>> _questions = [
    {
      'question_en': 'Where should you dispose of\\na used menstrual pad?',
      'question_ur': 'استعمال شدہ پیڈ کہاں پھینکنا چاہیے؟',
      'options': [
        {'en': 'In a covered dustbin', 'ur': 'ایک بند کوڑے دان میں'},
        {'en': 'In the toilet / drain', 'ur': 'بیت الخلاء میں'},
        {'en': 'In open ground outside', 'ur': 'کھلی زمین پر'}
      ],
      'correct': 0,
      'explanation': 'Always use a covered bin. Throwing in drains causes blockage and spreads infection to others.'
    },
    {
      'question_en': 'What is a normal average\\nmenstrual cycle length?',
      'question_ur': 'ماہواری کے معمول کے چکر کا اوسط دورانیہ کیا ہے؟',
      'options': [
        {'en': '15 to 20 days', 'ur': '15 سے 20 دن'},
        {'en': '21 to 35 days', 'ur': '21 سے 35 دن'},
        {'en': '45 to 60 days', 'ur': '45 سے 60 دن'}
      ],
      'correct': 1,
      'explanation': 'A healthy cycle lasts between 21 and 35 days. If it is shorter or longer, you should consult a doctor.'
    },
    {
      'question_en': 'How often should you\\nchange your pad?',
      'question_ur': 'پیڈ کتنی دیر بعد تبدیل کرنا چاہیے؟',
      'options': [
        {'en': 'Once a day', 'ur': 'دن میں ایک بار'},
        {'en': 'Every 4 to 6 hours', 'ur': 'ہر 4 سے 6 گھنٹے بعد'},
        {'en': 'Only when it is full', 'ur': 'صرف اس وقت جب وہ بھر جائے'}
      ],
      'correct': 1,
      'explanation': 'Changing your pad every 4 to 6 hours prevents bacterial growth and bad odor, keeping you safe from infections.'
    },
    {
      'question_en': 'Which nutrient is primarily lost\\nduring menstruation?',
      'question_ur': 'ماہواری کے دوران بنیادی طور پر کونسی غذائیت کم ہوتی ہے؟',
      'options': [
        {'en': 'Iron', 'ur': 'آئرن (فولاد)'},
        {'en': 'Vitamin C', 'ur': 'وٹامن سی'},
        {'en': 'Calcium', 'ur': 'کیلشیئم'}
      ],
      'correct': 0,
      'explanation': 'Blood loss lowers iron levels. Eating iron-rich foods like spinach and meat prevents weakness and fatigue.'
    },
    {
      'question_en': 'What is the best way\\nto relieve period cramps?',
      'question_ur': 'ماہواری کے درد کو کم کرنے کا بہترین طریقہ کیا ہے؟',
      'options': [
        {'en': 'Eating cold ice cream', 'ur': 'آئس کریم کھانا'},
        {'en': 'Using a warm heating pad', 'ur': 'گرم پانی کی بوتل کا استعمال'},
        {'en': 'Ignoring the pain', 'ur': 'درد کو نظر انداز کرنا'}
      ],
      'correct': 1,
      'explanation': 'A warm heating pad or bottle helps relax the uterine muscles and improves blood flow to reduce pain.'
    }
  ];

  void _submitAnswer() {"""
content = content.replace(quiz_screen_old_state, quiz_screen_new_state)

quiz_body_old = """            const Text('Where should you dispose of\\na used menstrual pad?', style: TextStyle(fontSize: 18, fontWeight: FontWeight.w900, color: kPlum, height: 1.3), textAlign: TextAlign.center),
            const SizedBox(height: 8),
            const Text('استعمال شدہ پیڈ کہاں پھینکنا چاہیے؟', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w700, color: kPlumMid), textAlign: TextAlign.center),
            const SizedBox(height: 32),
            _option(0, 'A', 'In a covered dustbin', 'ایک بند کوڑے دان میں', isCorrect: true),
            _option(1, 'B', 'In the toilet / drain', 'بیت الخلاء میں', isCorrect: false),
            _option(2, 'C', 'In open ground outside', 'کھلی زمین پر', isCorrect: false),
            
            if (_answered) Container(
              margin: const EdgeInsets.only(top: 24), padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(color: kSage.withOpacity(0.1), borderRadius: BorderRadius.circular(16), border: Border.all(color: kSage)),
              child: const Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Icon(Icons.lightbulb_outline, color: kSage, size: 24),
                SizedBox(width: 12),
                Expanded(child: Text('Correct! Always use a covered bin. Throwing in drains causes blockage and spreads infection to others.', style: TextStyle(color: Color(0xFF2D7A50), fontSize: 13, height: 1.5, fontWeight: FontWeight.w700))),
              ]),
            ),"""

quiz_body_new = """            Text(_questions[_current - 1]['question_en'], style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w900, color: kPlum, height: 1.3), textAlign: TextAlign.center),
            const SizedBox(height: 8),
            Text(_questions[_current - 1]['question_ur'], style: const TextStyle(fontSize: 15, fontWeight: FontWeight.w700, color: kPlumMid), textAlign: TextAlign.center),
            const SizedBox(height: 32),
            ...List.generate(_questions[_current - 1]['options'].length, (i) {
               return _option(i, String.fromCharCode(65 + i), _questions[_current - 1]['options'][i]['en'], _questions[_current - 1]['options'][i]['ur'], isCorrect: i == _questions[_current - 1]['correct']);
            }),
            
            if (_answered) Container(
              margin: const EdgeInsets.only(top: 24), padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(color: kSage.withOpacity(0.1), borderRadius: BorderRadius.circular(16), border: Border.all(color: kSage)),
              child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                const Icon(Icons.lightbulb_outline, color: kSage, size: 24),
                const SizedBox(width: 12),
                Expanded(child: Text(_selectedOption == _questions[_current - 1]['correct'] ? 'Correct! ${_questions[_current - 1]['explanation']}' : 'Incorrect. ${_questions[_current - 1]['explanation']}', style: const TextStyle(color: Color(0xFF2D7A50), fontSize: 13, height: 1.5, fontWeight: FontWeight.w700))),
              ]),
            ),"""
content = content.replace(quiz_body_old, quiz_body_new)


# 5. Append CycleTrackerScreen at the end
cycle_tracker_screen = """
// ═══════════════════════════════════════════════════════
// CYCLE TRACKER SCREEN
// ═══════════════════════════════════════════════════════
class CycleTrackerScreen extends StatefulWidget {
  const CycleTrackerScreen({super.key});
  @override
  State<CycleTrackerScreen> createState() => _CycleTrackerScreenState();
}

class _CycleTrackerScreenState extends State<CycleTrackerScreen> {
  late DateTime _selectedDate;
  late int _length;

  @override
  void initState() {
    super.initState();
    _selectedDate = cycleLastPeriod.value;
    _length = cycleLengthDays.value;
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      appBar: AppBar(
        title: const Text('Cycle Settings · میرا چکر', style: TextStyle(color: kPlum, fontWeight: FontWeight.w900)),
        backgroundColor: kWhite, elevation: 0,
        leading: IconButton(icon: const Icon(Icons.arrow_back, color: kInk), onPressed: () => Navigator.pop(context)),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(24),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          const Text('Last Period Started On:', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: kPlum)),
          const Text('پچھلی ماہواری کس دن شروع ہوئی؟', style: TextStyle(fontSize: 14, color: kPlumMid)),
          const SizedBox(height: 12),
          GestureDetector(
             onTap: () async {
                 final dt = await showDatePicker(
                    context: context, 
                    initialDate: _selectedDate, 
                    firstDate: DateTime.now().subtract(const Duration(days: 90)), 
                    lastDate: DateTime.now()
                 );
                 if (dt != null) setState(() => _selectedDate = dt);
             },
             child: Container(
               padding: const EdgeInsets.all(16),
               decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(12), border: Border.all(color: kRose.withOpacity(0.3))),
               child: Row(children: [
                 const Icon(Icons.calendar_today, color: kRose),
                 const SizedBox(width: 12),
                 Text('${_selectedDate.day}/${_selectedDate.month}/${_selectedDate.year}', style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w700)),
               ]),
             ),
          ),
          const SizedBox(height: 32),
          const Text('Average Cycle Length:', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: kPlum)),
          const Text('چکر کے دوران کتنے دن ہوتے ہیں؟', style: TextStyle(fontSize: 14, color: kPlumMid)),
          const SizedBox(height: 12),
          Container(
             padding: const EdgeInsets.all(8),
             decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(12), border: Border.all(color: kRose.withOpacity(0.3))),
             child: Row(mainAxisAlignment: MainAxisAlignment.center, children: [
               IconButton(
                 icon: const Icon(Icons.remove_circle_outline, color: kRose),
                 onPressed: () => setState(() { if(_length > 20) _length--; }),
               ),
               const SizedBox(width: 20),
               Text('$_length days', style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w900, color: kInk)),
               const SizedBox(width: 20),
               IconButton(
                 icon: const Icon(Icons.add_circle_outline, color: kRose),
                 onPressed: () => setState(() { if(_length < 45) _length++; }),
               ),
             ]),
          ),
          const SizedBox(height: 48),
          GestureDetector(
            onTap: () {
              cycleLastPeriod.value = _selectedDate;
              cycleLengthDays.value = _length;
              Navigator.pop(context);
            },
            child: Container(
              width: double.infinity,
              padding: const EdgeInsets.symmetric(vertical: 16),
              decoration: BoxDecoration(color: kRose, borderRadius: BorderRadius.circular(16)),
              child: const Text('Save Settings · محفوظ کریں', textAlign: TextAlign.center, style: TextStyle(color: kWhite, fontSize: 16, fontWeight: FontWeight.w800)),
            ),
          ),
        ]),
      )
    );
  }
}
"""
content += cycle_tracker_screen

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)
print("Patch applied successfully.")
