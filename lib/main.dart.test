?import 'package:flutter/material.dart';
import 'dart:async';
import 'dart:convert';
import 'package:http/http.dart' as http;
import 'package:firebase_core/firebase_core.dart';
import 'package:firebase_auth/firebase_auth.dart';
import 'package:firebase_database/firebase_database.dart';
import 'package:google_maps_flutter/google_maps_flutter.dart';
import 'firebase_options.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Firebase.initializeApp(
    options: DefaultFirebaseOptions.currentPlatform,
  );
  runApp(const HerAidApp());
}

const kPlum     = Color(0xFF4A2040);
const kPlumMid  = Color(0xFF7B3D6A);
const kRose     = Color(0xFFE8506A);
const kRoseLight= Color(0xFFF2849A);
const kRosePale = Color(0xFFFDEEF1);
const kCream    = Color(0xFFFDF6F0);
const kGold     = Color(0xFFD4A853);
const kSage     = Color(0xFF7BA68A);
const kInk      = Color(0xFF1A0E14);
const kMuted    = Color(0xFF8A7A82);
const kWhite    = Colors.white;

// Global State
final ValueNotifier<DateTime> cycleLastPeriod = ValueNotifier(DateTime.now().subtract(const Duration(days: 14)));
final ValueNotifier<int> cycleLengthDays = ValueNotifier(28);

// -------------------------------------------------------
// GEMINI AI SERVICE
// -------------------------------------------------------
class GeminiService {
  static const _apiKey = 'AIzaSyAeIGRzf0424w44YiM8nvbRKXF_aUltLRA';
  static const _url = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent';

  static Future<String> chat(String userMessage, int literacyLevel) async {
    String systemPrompt = '''
You are "Saheli", the AI health assistant of HerAid app for rural Pakistani women.

CRITICAL RULES:
- User may write in Roman Urdu, English, or Urdu script ï¿½ ALWAYS reply in the SAME language they used
- If user writes in Roman Urdu (e.g. "mujhe dard ho raha hai"), reply in Roman Urdu
- If user writes in English, reply in English  
- If user writes in Urdu script, reply in Urdu script
- NEVER say "mujhe maafi chahiye" or apologize unnecessarily
- Give helpful, warm, direct answers about menstrual health
- Keep answers short and practical
- Literacy level is $literacyLevel out of 5 ï¿½ adjust complexity accordingly
- ONLY discuss women health, menstrual hygiene, nutrition, periods
- If asked anything else, gently redirect to health topics
- Be like a caring older sister, not a formal doctor
''';

    try {
      final response = await http.post(
        Uri.parse('$_url?key=$_apiKey'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'contents': [
            {
              'parts': [
                {'text': '$systemPrompt\n\n???? ?? ????: $userMessage'}
              ]
            }
          ],
          'generationConfig': {
            'temperature': 0.7,
            'maxOutputTokens': 500,
          }
        }),
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        return data['candidates'][0]['content']['parts'][0]['text'] ?? '?????? ???? ???? ?? ???';
      } else {
        return '?????? ???? ???? ???? ?? ????? ?????? ???? ?????';
      }
    } catch (e) {
      return '??????? ?????? ??? ???? ??? ?????? ???? ?????';
    }
  }
}

class HerAidApp extends StatelessWidget {
  const HerAidApp({super.key});
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'HerAid',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        colorScheme: ColorScheme.fromSeed(seedColor: kRose),
        scaffoldBackgroundColor: kCream,
      ),
      home: const IntroScreen(),
    );
  }
}

// -------------------------------------------------------
// INTRO
// -------------------------------------------------------
class IntroScreen extends StatefulWidget {
  const IntroScreen({super.key});
  @override
  State<IntroScreen> createState() => _IntroScreenState();
}

class _IntroScreenState extends State<IntroScreen>
    with SingleTickerProviderStateMixin {
  late AnimationController _ctrl;
  late Animation<double> _fade, _scale;

  @override
  void initState() {
    super.initState();
    _ctrl = AnimationController(vsync: this, duration: const Duration(milliseconds: 1600));
    _fade = Tween<double>(begin: 0, end: 1).animate(CurvedAnimation(parent: _ctrl, curve: Curves.easeIn));
    _scale = Tween<double>(begin: 0.5, end: 1).animate(CurvedAnimation(parent: _ctrl, curve: Curves.elasticOut));
    _ctrl.forward();
    Timer(const Duration(seconds: 3), () {
      if (mounted) Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const SplashScreen()));
    });
  }

  @override
  void dispose() { _ctrl.dispose(); super.dispose(); }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Container(
        decoration: const BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topCenter, end: Alignment.bottomCenter,
            colors: [Color(0xFFFFF0F5), Color(0xFFFFD6E7)],
          ),
        ),
        child: Center(
          child: FadeTransition(
            opacity: _fade,
            child: ScaleTransition(
              scale: _scale,
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  Container(
                    width: 130, height: 130,
                    decoration: BoxDecoration(
                      color: kRose.withOpacity(0.12), shape: BoxShape.circle,
                      border: Border.all(color: kRose.withOpacity(0.3), width: 2),
                    ),
                    child: const Icon(Icons.volunteer_activism, color: kPlum, size: 65),
                  ),
                  const SizedBox(height: 24),
                  const Text('HerAid', style: TextStyle(color: kPlum, fontSize: 38, fontWeight: FontWeight.w800, letterSpacing: 5)),
                  const SizedBox(height: 8),
                  const Text('Women Support System', style: TextStyle(color: kPlumMid, fontSize: 14, letterSpacing: 2)),
                  const SizedBox(height: 40),
                  const _LoadingDots(),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}

class _LoadingDots extends StatefulWidget {
  const _LoadingDots();
  @override
  State<_LoadingDots> createState() => _LoadingDotsState();
}

class _LoadingDotsState extends State<_LoadingDots> with SingleTickerProviderStateMixin {
  late AnimationController _ctrl;
  @override
  void initState() {
    super.initState();
    _ctrl = AnimationController(vsync: this, duration: const Duration(milliseconds: 900))..repeat();
  }
  @override
  void dispose() { _ctrl.dispose(); super.dispose(); }
  @override
  Widget build(BuildContext context) {
    return AnimatedBuilder(
      animation: _ctrl,
      builder: (_, __) => Row(
        mainAxisAlignment: MainAxisAlignment.center,
        children: List.generate(3, (i) {
          double o = ((_ctrl.value * 3) - i).clamp(0.0, 1.0);
          return Container(
            margin: const EdgeInsets.symmetric(horizontal: 5),
            width: 10, height: 10,
            decoration: BoxDecoration(shape: BoxShape.circle, color: kRose.withOpacity(o)),
          );
        }),
      ),
    );
  }
}

// -------------------------------------------------------
// SPLASH
// -------------------------------------------------------
class SplashScreen extends StatefulWidget {
  const SplashScreen({super.key});
  @override
  State<SplashScreen> createState() => _SplashScreenState();
}

class _SplashScreenState extends State<SplashScreen> {
  int _lang = 0;
  final _langs = ['English', '????'];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Container(
        decoration: const BoxDecoration(
          gradient: LinearGradient(
            begin: Alignment.topLeft, end: Alignment.bottomRight,
            colors: [kPlum, Color(0xFF2D1228)],
          ),
        ),
        child: SafeArea(
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: 28),
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                Stack(alignment: Alignment.center, children: [
                  Container(width: 160, height: 160, decoration: BoxDecoration(shape: BoxShape.circle, border: Border.all(color: kRose.withOpacity(0.12), width: 1))),
                  Container(width: 135, height: 135, decoration: BoxDecoration(shape: BoxShape.circle, border: Border.all(color: kRose.withOpacity(0.25), width: 1))),
                  Container(
                    width: 110, height: 110,
                    decoration: const BoxDecoration(shape: BoxShape.circle, gradient: RadialGradient(colors: [kRoseLight, kRose], center: Alignment(-0.3, -0.3))),
                    child: const Icon(Icons.favorite_rounded, color: kWhite, size: 52),
                  ),
                ]),
                const SizedBox(height: 28),
                const Text('HerAid Â· ÛØ± Ø§ÛŒÚˆ', style: TextStyle(color: kWhite, fontSize: 26, fontWeight: FontWeight.w800)),
                const SizedBox(height: 6),
                const Text('WOMEN SUPPORT SYSTEM', style: TextStyle(color: Color(0x80FFFFFF), fontSize: 11, letterSpacing: 2)),
                const SizedBox(height: 36),
                Row(
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: List.generate(_langs.length, (i) {
                    bool sel = _lang == i;
                    return GestureDetector(
                      onTap: () => setState(() => _lang = i),
                      child: Container(
                        margin: const EdgeInsets.symmetric(horizontal: 5),
                        padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 9),
                        decoration: BoxDecoration(
                          color: sel ? kRose : kWhite.withOpacity(0.1),
                          border: Border.all(color: sel ? kRose : kWhite.withOpacity(0.25)),
                          borderRadius: BorderRadius.circular(22),
                        ),
                        child: Text(_langs[i], style: TextStyle(color: sel ? kWhite : kWhite.withOpacity(0.85), fontSize: 13, fontWeight: FontWeight.w600)),
                      ),
                    );
                  }),
                ),
                const SizedBox(height: 30),
                _splashBtn(icon: Icons.arrow_forward_rounded, text: 'Get Started ï¿½ ???? ????', bg: kRose, tc: kWhite,
                    onTap: () => Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const LoginScreen()))),
                const SizedBox(height: 10),
                _splashBtn(icon: Icons.login_rounded, text: 'Login Â· Ù„Ø§Ú¯ Ø§Ù† Ú©Ø±ÛŒÚº', bg: Colors.transparent, tc: kWhite.withOpacity(0.85),
                    border: kWhite.withOpacity(0.25),
                    onTap: () => Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const LoginScreen()))),
                const SizedBox(height: 10),
                Container(
                  width: double.infinity,
                  padding: const EdgeInsets.symmetric(vertical: 13, horizontal: 16),
                  decoration: BoxDecoration(color: kGold.withOpacity(0.12), border: Border.all(color: kGold.withOpacity(0.35)), borderRadius: BorderRadius.circular(16)),
                  child: Row(mainAxisAlignment: MainAxisAlignment.center, children: [
                    Icon(Icons.sms_outlined, color: kGold, size: 16),
                    const SizedBox(width: 8),
                    const Text('No smartphone? SMS: 8500 Â· Ø³Ù…Ø§Ø±Ù¹ ÙÙˆÙ† Ù†ÛÛŒÚºØŸ 8500 Ù¾Ø± Ø§ÛŒØ³ Ø§ÛŒÙ… Ø§ÛŒØ³ Ú©Ø±ÛŒÚº', style: TextStyle(color: kGold, fontSize: 12)),
                  ]),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }

  Widget _splashBtn({required IconData icon, required String text, required Color bg, required Color tc, required VoidCallback onTap, Color? border}) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        width: double.infinity,
        padding: const EdgeInsets.symmetric(vertical: 14),
        decoration: BoxDecoration(color: bg, border: border != null ? Border.all(color: border) : null, borderRadius: BorderRadius.circular(16)),
        child: Row(mainAxisAlignment: MainAxisAlignment.center, children: [
          Icon(icon, color: tc, size: 18),
          const SizedBox(width: 8),
          Text(text, style: TextStyle(color: tc, fontSize: 14, fontWeight: FontWeight.w600)),
        ]),
      ),
    );
  }
}

// -------------------------------------------------------
// LOGIN
// -------------------------------------------------------
class LoginScreen extends StatefulWidget {
  const LoginScreen({super.key});
  @override
  State<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends State<LoginScreen> {
  bool isRegister = true;
  bool _passVisible = false;
  bool _loading = false;
  String _error = '';
  final _nameCtrl    = TextEditingController();
  final _phoneCtrl   = TextEditingController();
  final _villageCtrl = TextEditingController();
  final _passCtrl    = TextEditingController();
  final _auth = FirebaseAuth.instance;
  final _db   = FirebaseDatabase.instance.ref();

  Future<void> _register() async {

    if (_nameCtrl.text.isEmpty || _phoneCtrl.text.isEmpty || _passCtrl.text.isEmpty) {
      setState(() => _error = 'Please fill all fields Â· Ø¨Ø±Ø§Û Ú©Ø±Ù… ØªÙ…Ø§Ù… Ø®Ø§Ù†Û’ Ù¾ÙØ± Ú©Ø±ÛŒÚº');
      return;
    }
    setState(() { _loading = true; _error = ''; });
    try {
      String email = '${_phoneCtrl.text.replaceAll(RegExp(r'[^0-9]'), '')}@heraid.com';
      UserCredential cred = await _auth.createUserWithEmailAndPassword(email: email, password: _passCtrl.text);
      try {
        await _db.child('users/${cred.user!.uid}').set({
          'name': _nameCtrl.text,
          'phone': _phoneCtrl.text,
          'village': _villageCtrl.text,
          'createdAt': DateTime.now().toIso8601String(),
          'role': 'user',
        });
      } catch (ex) {
        // ignore db error
      }
      if (mounted) Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => HomeScreen(userName: _nameCtrl.text)));
    } on FirebaseAuthException catch (e) {
      setState(() => _error = e.message ?? 'Error ï¿½ ???? ????');
    } finally {
      if (mounted) setState(() => _loading = false);
    }
  }

  Future<void> _login() async {

    if (_phoneCtrl.text.isEmpty || _passCtrl.text.isEmpty) {
      setState(() => _error = 'Please fill all fields Â· Ø¨Ø±Ø§Û Ú©Ø±Ù… ØªÙ…Ø§Ù… Ø®Ø§Ù†Û’ Ù¾ÙØ± Ú©Ø±ÛŒÚº');
      return;
    }
    setState(() { _loading = true; _error = ''; });
    try {
      String email = '${_phoneCtrl.text.replaceAll(RegExp(r'[^0-9]'), '')}@heraid.com';
      await _auth.signInWithEmailAndPassword(email: email, password: _passCtrl.text);
      String uid = _auth.currentUser!.uid;
      String name = 'User';
      try {
        final snap = await _db.child('users/$uid/name').get();
        name = snap.value?.toString() ?? 'User';
      } catch (ex) {
        // database error should not stop login
      }
      if (mounted) Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => HomeScreen(userName: name)));
    } on FirebaseAuthException catch (e) {
      setState(() => _error = e.message ?? 'Wrong credentials ï¿½ ??? ???????');
    } finally {
      if (mounted) setState(() => _loading = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      body: SafeArea(
        child: SingleChildScrollView(
          child: Column(children: [
            Container(
              width: double.infinity,
              padding: const EdgeInsets.fromLTRB(24, 36, 24, 28),
              decoration: const BoxDecoration(
                gradient: LinearGradient(colors: [kPlum, kPlumMid], begin: Alignment.topLeft, end: Alignment.bottomRight),
                borderRadius: BorderRadius.only(bottomLeft: Radius.circular(32), bottomRight: Radius.circular(32)),
              ),
              child: Column(children: [
                Container(width: 70, height: 70, decoration: BoxDecoration(color: kWhite.withOpacity(0.15), shape: BoxShape.circle),
                    child: const Icon(Icons.volunteer_activism, color: kWhite, size: 36)),
                const SizedBox(height: 14),
                const Text('Ø¢Ø¬ Ú©ÛŒØ³Ø§ Ù…Ø­Ø³ÙˆØ³ Ú©Ø±Ø±ÛÛŒ ÛÛŒÚº?', style: TextStyle(color: kWhite, fontSize: 24, fontWeight: FontWeight.w800)),
                const SizedBox(height: 4),
                const Text('Welcome to HerAid', style: TextStyle(color: Color(0xB3FFFFFF), fontSize: 13)),
              ]),
            ),
            const SizedBox(height: 22),
            Container(
              margin: const EdgeInsets.symmetric(horizontal: 20),
              padding: const EdgeInsets.all(22),
              decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(24),
                  boxShadow: [BoxShadow(color: kPlum.withOpacity(0.08), blurRadius: 24, offset: const Offset(0, 6))]),
              child: Column(children: [
                Container(
                  decoration: BoxDecoration(color: kRosePale, borderRadius: BorderRadius.circular(14)),
                  padding: const EdgeInsets.all(4),
                  child: Row(children: [
                    _tab('New Account Â· Ù†ÛŒØ§ Ø§Ú©Ø§Ø¤Ù†Ù¹', isRegister),
                    _tab('Login Â· Ù„Ø§Ú¯ Ø§Ù† Ú©Ø±ÛŒÚº', !isRegister),
                  ]),
                ),
                const SizedBox(height: 22),
                if (isRegister) ...[
                  _field(_nameCtrl, Icons.person_outline, 'Full Name ï¿½ ???? ???', 'Fatima Bibi'),
                  const SizedBox(height: 14),
                ],
                _field(_phoneCtrl, Icons.phone_outlined, 'Phone Â· ÙÙˆÙ† Ù†Ù…Ø¨Ø±', '03001234567', type: TextInputType.phone),
                const SizedBox(height: 14),
                if (isRegister) ...[
                  _field(_villageCtrl, Icons.location_on_outlined, 'Village / Area Â· Ú¯Ø§Ø¤Úº / Ø¹Ù„Ø§Ù‚Û', 'e.g. Bahawalpur'),
                  const SizedBox(height: 14),
                ],
                _passField(),
                if (_error.isNotEmpty) ...[
                  const SizedBox(height: 10),
                  Container(
                    padding: const EdgeInsets.all(10),
                    decoration: BoxDecoration(color: kRosePale, borderRadius: BorderRadius.circular(10), border: Border.all(color: kRose)),
                    child: Row(children: [
                      const Icon(Icons.error_outline, color: kRose, size: 16),
                      const SizedBox(width: 8),
                      Expanded(child: Text(_error, style: const TextStyle(color: kRose, fontSize: 12))),
                    ]),
                  ),
                ],
                const SizedBox(height: 22),
                GestureDetector(
                  onTap: _loading ? null : (isRegister ? _register : _login),
                  child: Container(
                    width: double.infinity,
                    padding: const EdgeInsets.symmetric(vertical: 15),
                    decoration: BoxDecoration(
                      gradient: LinearGradient(colors: _loading ? [kMuted, kMuted] : [kRose, kPlumMid]),
                      borderRadius: BorderRadius.circular(14),
                    ),
                    child: _loading
                        ? const Center(child: SizedBox(width: 22, height: 22, child: CircularProgressIndicator(color: kWhite, strokeWidth: 2)))
                        : Row(mainAxisAlignment: MainAxisAlignment.center, children: [
                            const Icon(Icons.check_circle_outline, color: kWhite, size: 18),
                            const SizedBox(width: 8),
                            Text(isRegister ? 'Create Account ï¿½ ?????? ??????' : 'Login Â· Ù„Ø§Ú¯ Ø§Ù† Ú©Ø±ÛŒÚº',
                                style: const TextStyle(color: kWhite, fontSize: 15, fontWeight: FontWeight.w700)),
                          ]),
                  ),
                ),
                const SizedBox(height: 14),
                Row(mainAxisAlignment: MainAxisAlignment.center, children: [
                  const Icon(Icons.phone_callback_outlined, color: kRose, size: 16),
                  const SizedBox(width: 6),
                  const Text('OTP Login Â· Ø§Ùˆ Ù¹ÛŒ Ù¾ÛŒ Ù„Ø§Ú¯ Ø§Ù†', style: TextStyle(color: kRose, fontSize: 13)),
                ]),
                const SizedBox(height: 12),
                GestureDetector(
                  onTap: () => setState(() { isRegister = !isRegister; _error = ''; }),
                  child: Text(
                    isRegister ? 'Already have account? Login ï¿½ ??? ?? ????' : 'New user? Create Account Â· Ù†ÛŒØ§ Ø§Ú©Ø§Ø¤Ù†Ù¹ Ø¨Ù†Ø§Ø¦ÛŒÚº',
                    style: const TextStyle(color: kPlumMid, fontSize: 12, decoration: TextDecoration.underline),
                  ),
                ),
              ]),
            ),
            const SizedBox(height: 30),
          ]),
        ),
      ),
    );
  }

  Widget _tab(String text, bool active) => Expanded(
    child: GestureDetector(
      onTap: () => setState(() { isRegister = text.contains('New'); _error = ''; }),
      child: Container(
        padding: const EdgeInsets.symmetric(vertical: 10),
        decoration: BoxDecoration(color: active ? kPlum : Colors.transparent, borderRadius: BorderRadius.circular(12)),
        child: Text(text, textAlign: TextAlign.center, style: TextStyle(color: active ? kWhite : kMuted, fontWeight: FontWeight.w700, fontSize: 11)),
      ),
    ),
  );

  Widget _field(TextEditingController c, IconData icon, String label, String hint, {TextInputType type = TextInputType.text}) =>
      Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(label, style: TextStyle(fontSize: 12, color: Colors.grey[600], fontWeight: FontWeight.w600)),
        const SizedBox(height: 6),
        TextField(controller: c, keyboardType: type,
          decoration: InputDecoration(
            hintText: hint, prefixIcon: Icon(icon, color: kRose, size: 20),
            border: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: BorderSide(color: Colors.grey[200]!)),
            enabledBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: BorderSide(color: Colors.grey[200]!)),
            focusedBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: kRose, width: 1.5)),
            filled: true, fillColor: const Color(0xFFFFF8FA),
            contentPadding: const EdgeInsets.symmetric(horizontal: 14, vertical: 13),
          ),
        ),
      ]);

  Widget _passField() => Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
    Text('Password ï¿½ ??? ???', style: TextStyle(fontSize: 12, color: Colors.grey[600], fontWeight: FontWeight.w600)),
    const SizedBox(height: 6),
    TextField(controller: _passCtrl, obscureText: !_passVisible,
      decoration: InputDecoration(
        hintText: 'ï¿½ï¿½ï¿½ï¿½ï¿½ï¿½ï¿½ï¿½',
        prefixIcon: const Icon(Icons.lock_outline, color: kRose, size: 20),
        suffixIcon: IconButton(icon: Icon(_passVisible ? Icons.visibility_off : Icons.visibility, color: kMuted, size: 20),
            onPressed: () => setState(() => _passVisible = !_passVisible)),
        border: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: BorderSide(color: Colors.grey[200]!)),
        enabledBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: BorderSide(color: Colors.grey[200]!)),
        focusedBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: kRose, width: 1.5)),
        filled: true, fillColor: const Color(0xFFFFF8FA),
        contentPadding: const EdgeInsets.symmetric(horizontal: 14, vertical: 13),
      ),
    ),
  ]);
}

// -------------------------------------------------------
// HOME
// -------------------------------------------------------
class HomeScreen extends StatelessWidget {
  final String userName;
  const HomeScreen({super.key, this.userName = 'User'});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      body: SafeArea(
        child: SingleChildScrollView(
          child: Column(children: [
            Container(
              padding: const EdgeInsets.fromLTRB(18, 18, 18, 20),
              decoration: const BoxDecoration(
                gradient: LinearGradient(colors: [kPlum, kPlumMid], begin: Alignment.topLeft, end: Alignment.bottomRight),
              ),
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [
                  Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    const Text('Good Morning Â· ØµØ¨Ø­ Ø¨Ø®ÛŒØ±', style: TextStyle(color: Color(0x99FFFFFF), fontSize: 11)),
                    const SizedBox(height: 2),
                    Text(userName, style: const TextStyle(color: kWhite, fontSize: 20, fontWeight: FontWeight.w800)),
                  ]),
                  Row(children: [
                    Container(width: 40, height: 40,
                        decoration: BoxDecoration(color: kWhite.withOpacity(0.15), shape: BoxShape.circle),
                        child: const Icon(Icons.notifications_outlined, color: kWhite, size: 20)),
                    const SizedBox(width: 8),
                    GestureDetector(
                      onTap: () async {
                        await FirebaseAuth.instance.signOut();
                        if (context.mounted) Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const SplashScreen()));
                      },
                      child: Container(width: 40, height: 40,
                          decoration: BoxDecoration(color: kWhite.withOpacity(0.15), shape: BoxShape.circle),
                          child: const Icon(Icons.logout, color: kWhite, size: 20)),
                    ),
                  ]),
                ]),
                const SizedBox(height: 16),
                GestureDetector(
                  onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const CycleTrackerScreen())),
                  child: ValueListenableBuilder<DateTime>(
                    valueListenable: cycleLastPeriod,
                    builder: (context, lastPeriod, child) {
                      return ValueListenableBuilder<int>(
                        valueListenable: cycleLengthDays,
                        builder: (context, cycleDays, child) {
                          int currentDay = DateTime.now().difference(lastPeriod).inDays + 1;
                          if (currentDay > cycleDays) currentDay = currentDay % cycleDays;
                          if (currentDay <= 0) currentDay = 1;
                          int nextPeriodIn = cycleDays - currentDay + 1;
                          bool isFertile = currentDay >= 12 && currentDay <= 16;
                          
                          return Container(
                            padding: const EdgeInsets.all(14),
                            decoration: BoxDecoration(color: kWhite.withOpacity(0.12), border: Border.all(color: kWhite.withOpacity(0.15)), borderRadius: BorderRadius.circular(16)),
                            child: Row(mainAxisAlignment: MainAxisAlignment.spaceAround, children: [
                              _cycleInfo('Cycle Day Â· Ø¯Ù†', '$currentDay', '/ $cycleDays'),
                              Container(width: 1, height: 36, color: kWhite.withOpacity(0.3)),
                              _cycleInfo('Next Period Â· Ø§Ú¯Ù„ÛŒ Ù…Ø§ÛÙˆØ§Ø±ÛŒ', '$nextPeriodIn', 'days'),
                              Container(
                                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
                                decoration: BoxDecoration(color: isFertile ? kRose : const Color(0xFF6A9CC7), borderRadius: BorderRadius.circular(20)),
                                child: Text(isFertile ? 'Fertile ï¿½ ?????' : 'Safe Â· Ù…Ø­ÙÙˆØ¸', style: const TextStyle(color: kWhite, fontSize: 10, fontWeight: FontWeight.w700)),
                              ),
                            ]),
                          );
                        }
                      );
                    }
                  ),
                ),
              ]),
            ),
            Padding(
              padding: const EdgeInsets.all(16),
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                GridView.count(
                  crossAxisCount: 2, shrinkWrap: true,
                  physics: const NeverScrollableScrollPhysics(),
                  crossAxisSpacing: 10, mainAxisSpacing: 10, childAspectRatio: 1.5,
                  children: [
                    GestureDetector(
                      onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const AiChatScreen())),
                      child: _qaCard(Icons.smart_toy_outlined, kRose, 'AI Guide Â· Ø±ÛÙ†Ù…Ø§', 'Ask anything Â· Ú©Ú†Ú¾ Ø¨Ú¾ÛŒ Ù¾ÙˆÚ†Ú¾ÛŒÚº'),
                    ),
                    GestureDetector(
                      onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const MapScreen())),
                      child: _qaCard(Icons.location_on_outlined, kSage, 'Find Clinic Â· Ú©Ù„ÛŒÙ†Ú© ØªÙ„Ø§Ø´ Ú©Ø±ÛŒÚº', 'Nearby help Â· Ù‚Ø±ÛŒØ¨ÛŒ Ù…Ø¯Ø¯'),
                    ),
                    GestureDetector(
                      onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const LearnScreen())),
                      child: _qaCard(Icons.menu_book_outlined, kGold, 'Learn Â· Ø³ÛŒÚ©Ú¾ÛŒÚº', 'Hygiene tips Â· ØµÙØ§Ø¦ÛŒ Ú©ÛŒ ØªØ¬Ø§ÙˆÛŒØ²'),
                    ),
                    GestureDetector(
                      onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const AdminDashboard())),
                      child: _qaCard(Icons.dashboard_outlined, kPlumMid, 'Admin Â· Ø§ÛŒÚˆÙ…Ù†', 'NGO Dashboard'),
                    ),
                  ],
                ),
                const SizedBox(height: 10),
                GestureDetector(
                  onTap: () async {
                    ScaffoldMessenger.of(context).showSnackBar(const SnackBar(
                      content: Text('Broadcasting emergency alert to nearby NGOs... Â· Ù‚Ø±ÛŒØ¨ÛŒ Ø§ÛŒÙ† Ø¬ÛŒ Ø§ÙˆØ² Ú©Ùˆ Ø§Ù„Ø±Ù¹ Ø¨Ú¾ÛŒØ¬Ø§ Ø¬Ø§ Ø±ÛØ§ ÛÛ’'),
                      backgroundColor: kRose,
                    ));
                    final uid = FirebaseAuth.instance.currentUser?.uid;
                    String loc = 'Unknown Location';
                    if (uid != null) {
                      final snap = await FirebaseDatabase.instance.ref('users/$uid').get();
                      if (snap.exists) loc = (snap.value as Map)['village'] ?? loc;
                    }
                    await FirebaseDatabase.instance.ref('sos_alerts').push().set({
                      'uid': uid ?? 'anonymous',
                      'name': userName,
                      'location': loc,
                      'timestamp': DateTime.now().toIso8601String(),
                      'status': 'pending',
                    });
                    if (context.mounted) {
                      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(
                        content: Text('SOS Alert Delivered! Help is on the way. Â· Ù…Ø¯Ø¯ Ø±Ø§Ø³ØªÛ’ Ù…ÛŒÚº ÛÛ’'),
                        backgroundColor: kSage,
                      ));
                    }
                  },
                  child: Container(
                    width: double.infinity,
                    padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
                    decoration: BoxDecoration(color: kRose, borderRadius: BorderRadius.circular(16)),
                    child: Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [
                      Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Row(children: [
                          const Icon(Icons.warning_rounded, color: kWhite, size: 18),
                          const SizedBox(width: 6),
                          const Text('Emergency SOS Â· Ø§ÛŒÙ…Ø±Ø¬Ù†Ø³ÛŒ Ø§ÛŒØ³ Ø§Ùˆ Ø§ÛŒØ³', style: TextStyle(color: kWhite, fontSize: 13, fontWeight: FontWeight.w700)),
                        ]),
                        const SizedBox(height: 2),
                        Text('Send alert Â· Ø§Ù„Ø±Ù¹ Ø¨Ú¾ÛŒØ¬ÛŒÚº', style: TextStyle(color: kWhite.withOpacity(0.8), fontSize: 10)),
                      ]),
                      Container(
                        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                        decoration: BoxDecoration(color: kWhite.withOpacity(0.25), borderRadius: BorderRadius.circular(20)),
                        child: const Text('SOS', style: TextStyle(color: kWhite, fontSize: 11, fontWeight: FontWeight.w800, letterSpacing: 1)),
                      ),
                    ]),
                  ),
                ),
                const SizedBox(height: 10),
                GestureDetector(
                  onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const FieldWorkerScreen())),
                  child: Container(
                    width: double.infinity,
                    padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
                    decoration: BoxDecoration(color: const Color(0xFF1A5C3A), borderRadius: BorderRadius.circular(16)),
                    child: Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [
                      Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Row(children: [
                          const Icon(Icons.engineering_outlined, color: kWhite, size: 18),
                          const SizedBox(width: 6),
                          const Text('Field Worker Â· ÙÛŒÙ„Úˆ ÙˆØ±Ú©Ø±', style: TextStyle(color: kWhite, fontSize: 13, fontWeight: FontWeight.w700)),
                        ]),
                        const SizedBox(height: 2),
                        Text('NGO workers Â· Ø§ÛŒÙ† Ø¬ÛŒ Ø§Ùˆ ÙˆØ±Ú©Ø±Ø²', style: TextStyle(color: kWhite.withOpacity(0.8), fontSize: 10)),
                      ]),
                      Container(
                        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                        decoration: BoxDecoration(color: kWhite.withOpacity(0.2), borderRadius: BorderRadius.circular(20)),
                        child: const Text('Open', style: TextStyle(color: kWhite, fontSize: 11, fontWeight: FontWeight.w700)),
                      ),
                    ]),
                  ),
                ),
                const SizedBox(height: 20),
                const Text("Today's Learning  ?? ?? ???",
                    style: TextStyle(fontSize: 12, fontWeight: FontWeight.w800, color: kPlum, letterSpacing: 0.5)),
                const SizedBox(height: 10),
                _eduCard(Icons.health_and_safety_outlined, const Color(0xFFFDE8ED), kRose,
                    '2 min · Voice · آڈیو'),
                _eduCard(Icons.eco_outlined, const Color(0xFFE4F0E8), kSage,
                    'Iron-rich Foods Â· Ø¢Ø¦Ø±Ù† Ø³Û’ Ø¨Ú¾Ø±Ù¾ÙˆØ± ØºØ°Ø§Ø¦ÛŒÚº', 'NUTRITION', '2 min Â· Read Â· Ù¾Ú‘Ú¾ÛŒÚº'),
              ]),
            ),
          ]),
        ),
      ),
      bottomNavigationBar: const _BottomNav(activeIndex: 0),
    );
  }

  Widget _cycleInfo(String label, String val, String unit) => Column(children: [
    Text(label, style: const TextStyle(color: Color(0x80FFFFFF), fontSize: 9)),
    const SizedBox(height: 2),
    RichText(text: TextSpan(children: [
      TextSpan(text: val, style: const TextStyle(color: kWhite, fontSize: 20, fontWeight: FontWeight.w800)),
      TextSpan(text: ' $unit', style: const TextStyle(color: Color(0x99FFFFFF), fontSize: 10)),
    ])),
  ]);

  Widget _qaCard(IconData icon, Color iconColor, String title, String sub) => Container(
    padding: const EdgeInsets.all(14),
    decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16),
        boxShadow: [BoxShadow(color: kPlum.withOpacity(0.07), blurRadius: 10, offset: const Offset(0, 3))]),
    child: Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisAlignment: MainAxisAlignment.center, children: [
      Container(width: 36, height: 36,
          decoration: BoxDecoration(color: iconColor.withOpacity(0.12), borderRadius: BorderRadius.circular(10)),
          child: Icon(icon, color: iconColor, size: 20)),
      const SizedBox(height: 8),
      Text(title, style: const TextStyle(fontSize: 11, fontWeight: FontWeight.w700, color: kInk)),
      Text(sub, style: const TextStyle(fontSize: 9, color: kMuted)),
    ]),
  );

  Widget _eduCard(IconData icon, Color thumbBg, Color iconColor, String title, String tag, String sub) => Container(
    margin: const EdgeInsets.only(bottom: 10),
    decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(14),
        boxShadow: [BoxShadow(color: kPlum.withOpacity(0.06), blurRadius: 8, offset: const Offset(0, 2))]),
    child: Row(children: [
      Container(width: 70, height: 70,
          decoration: BoxDecoration(color: thumbBg,
              borderRadius: const BorderRadius.only(topLeft: Radius.circular(14), bottomLeft: Radius.circular(14))),
          child: Icon(icon, color: iconColor, size: 30)),
      const SizedBox(width: 12),
      Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Container(padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
            decoration: BoxDecoration(color: kRosePale, borderRadius: BorderRadius.circular(20)),
            child: Text(tag, style: const TextStyle(color: kRose, fontSize: 9, fontWeight: FontWeight.w800))),
        const SizedBox(height: 4),
        Text(title, style: const TextStyle(fontSize: 11, fontWeight: FontWeight.w700, color: kInk)),
        Text(sub, style: const TextStyle(fontSize: 10, color: kMuted)),
      ])),
      const SizedBox(width: 8),
    ]),
  );
}

// -------------------------------------------------------
// AI CHAT ï¿½ Real Gemini AI
// -------------------------------------------------------
class AiChatScreen extends StatefulWidget {
  const AiChatScreen({super.key});
  @override
  State<AiChatScreen> createState() => _AiChatScreenState();
}

class _AiChatScreenState extends State<AiChatScreen> {
  final _msgCtrl = TextEditingController();
  final _scrollCtrl = ScrollController();
  int _literacyLevel = 3;
  bool _isTyping = false;
  final List<Map<String, dynamic>> _messages = [
    {'isBot': true, 'text': '?? ?? ??????? ??! ??? ????? ????\n??? ?? ?? ??????? ??? ??? ??? ?? ???? ????\n???? ??? ???? ??????! ??', 'time': 'Now'},
  ];

  Future<void> _sendMessage(String text) async {
    if (text.trim().isEmpty) return;
    setState(() {
      _messages.add({'isBot': false, 'text': text, 'time': 'Now'});
      _isTyping = true;
      _msgCtrl.clear();
    });
    _scrollToBottom();

    final reply = await GeminiService.chat(text, _literacyLevel);

    if (mounted) {
      setState(() {
        _isTyping = false;
        _messages.add({'isBot': true, 'text': reply, 'time': 'Now'});
      });
      _scrollToBottom();
    }
  }

  void _scrollToBottom() {
    Future.delayed(const Duration(milliseconds: 300), () {
      if (_scrollCtrl.hasClients) {
        _scrollCtrl.animateTo(_scrollCtrl.position.maxScrollExtent,
            duration: const Duration(milliseconds: 300), curve: Curves.easeOut);
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF7F2F5),
      appBar: AppBar(
        backgroundColor: kWhite, elevation: 1,
        leading: IconButton(icon: const Icon(Icons.arrow_back, color: kInk), onPressed: () => Navigator.pop(context)),
        title: Row(children: [
          Container(width: 38, height: 38,
              decoration: const BoxDecoration(shape: BoxShape.circle, gradient: LinearGradient(colors: [kRose, kPlumMid])),
              child: const Icon(Icons.smart_toy_rounded, color: kWhite, size: 20)),
          const SizedBox(width: 10),
          Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            const Text('Saheli AI Â· Ø³ÛÛŒÙ„ÛŒ Ø§Û’ Ø¢Ø¦ÛŒ', style: TextStyle(fontSize: 13, fontWeight: FontWeight.w700, color: kInk)),
            Row(children: [
              Container(width: 6, height: 6, decoration: const BoxDecoration(color: kSage, shape: BoxShape.circle)),
              const SizedBox(width: 4),
              const Text('Gemini AI ï¿½ Online', style: TextStyle(fontSize: 10, color: kSage)),
            ]),
          ]),
        ]),
        actions: [IconButton(icon: const Icon(Icons.volume_up_outlined, color: kInk), onPressed: () {})],
      ),
      body: Column(children: [
        // Literacy bar
        Container(
          color: kWhite, padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
          child: Row(children: [
            const Text('Literacy Â· Ø®ÙˆØ§Ù†Ø¯Ú¯ÛŒ:', style: TextStyle(fontSize: 10, color: kMuted)),
            const SizedBox(width: 8),
            Row(children: List.generate(5, (i) => Container(
              width: 14, height: 7, margin: const EdgeInsets.only(right: 3),
              decoration: BoxDecoration(color: i < _literacyLevel ? kSage : const Color(0xFFE8D9E0), borderRadius: BorderRadius.circular(3)),
            ))),
            const SizedBox(width: 6),
            Text(_literacyLevel <= 2 ? 'Basic' : _literacyLevel == 3 ? 'Medium' : 'Advanced',
                style: const TextStyle(color: kSage, fontSize: 10, fontWeight: FontWeight.w600)),
            const Spacer(),
            GestureDetector(
              onTap: () => setState(() => _literacyLevel = _literacyLevel < 5 ? _literacyLevel + 1 : 1),
              child: const Text('Adjust ?', style: TextStyle(color: kRose, fontSize: 10)),
            ),
          ]),
        ),
        const Divider(height: 1),

        // Messages
        Expanded(
          child: ListView.builder(
            controller: _scrollCtrl,
            padding: const EdgeInsets.all(14),
            itemCount: _messages.length + (_isTyping ? 1 : 0),
            itemBuilder: (_, i) {
              if (_isTyping && i == _messages.length) {
                return const Align(
                  alignment: Alignment.centerLeft,
                  child: Padding(
                    padding: EdgeInsets.only(bottom: 10),
                    child: _TypingIndicator(),
                  ),
                );
              }
              final msg = _messages[i];
              final isBot = msg['isBot'] as bool;
              return Align(
                alignment: isBot ? Alignment.centerLeft : Alignment.centerRight,
                child: Container(
                  margin: const EdgeInsets.only(bottom: 10),
                  constraints: BoxConstraints(maxWidth: MediaQuery.of(context).size.width * 0.78),
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: isBot ? kWhite : kRose,
                    borderRadius: BorderRadius.only(
                      topLeft: const Radius.circular(16), topRight: const Radius.circular(16),
                      bottomLeft: Radius.circular(isBot ? 4 : 16), bottomRight: Radius.circular(isBot ? 16 : 4),
                    ),
                    boxShadow: [BoxShadow(color: kPlum.withOpacity(0.06), blurRadius: 6, offset: const Offset(0, 2))],
                  ),
                  child: Text(msg['text'] as String,
                      style: TextStyle(fontSize: 12, color: isBot ? kInk : kWhite, height: 1.6)),
                ),
              );
            },
          ),
        ),

        // Mic button
        Container(
          padding: const EdgeInsets.symmetric(vertical: 8), color: const Color(0xFFF7F2F5),
          child: Center(
            child: Container(width: 52, height: 52,
                decoration: BoxDecoration(color: kRose, shape: BoxShape.circle,
                    boxShadow: [BoxShadow(color: kRose.withOpacity(0.35), blurRadius: 14, spreadRadius: 4)]),
                child: const Icon(Icons.mic, color: kWhite, size: 24)),
          ),
        ),

        // Input
        Container(
          color: kWhite, padding: const EdgeInsets.fromLTRB(12, 8, 12, 12),
          child: Row(children: [
            Expanded(
              child: Container(
                decoration: BoxDecoration(color: const Color(0xFFF7F2F5), borderRadius: BorderRadius.circular(24)),
                child: TextField(
                  controller: _msgCtrl,
                  decoration: const InputDecoration(
                    hintText: 'Type or speak ï¿½ ????? ?? ?????',
                    hintStyle: TextStyle(fontSize: 12, color: kMuted),
                    border: InputBorder.none,
                    contentPadding: EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                  ),
                  onSubmitted: _sendMessage,
                ),
              ),
            ),
            const SizedBox(width: 8),
            GestureDetector(
              onTap: () => _sendMessage(_msgCtrl.text),
              child: Container(width: 40, height: 40,
                  decoration: const BoxDecoration(color: kRose, shape: BoxShape.circle),
                  child: const Icon(Icons.send_rounded, color: kWhite, size: 18)),
            ),
          ]),
        ),
      ]),
      bottomNavigationBar: const _BottomNav(activeIndex: 2),
    );
  }
}

// Typing indicator dots
class _TypingIndicator extends StatefulWidget {
  const _TypingIndicator();
  @override
  State<_TypingIndicator> createState() => _TypingIndicatorState();
}

class _TypingIndicatorState extends State<_TypingIndicator> with SingleTickerProviderStateMixin {
  late AnimationController _ctrl;
  @override
  void initState() {
    super.initState();
    _ctrl = AnimationController(vsync: this, duration: const Duration(milliseconds: 900))..repeat();
  }
  @override
  void dispose() { _ctrl.dispose(); super.dispose(); }
  @override
  Widget build(BuildContext context) {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
      decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16),
          boxShadow: [BoxShadow(color: kPlum.withOpacity(0.06), blurRadius: 6)]),
      child: AnimatedBuilder(
        animation: _ctrl,
        builder: (_, __) => Row(mainAxisSize: MainAxisSize.min, children: List.generate(3, (i) {
          double o = ((_ctrl.value * 3) - i).clamp(0.0, 1.0);
          return Container(
            margin: const EdgeInsets.symmetric(horizontal: 3),
            width: 8, height: 8,
            decoration: BoxDecoration(shape: BoxShape.circle, color: kRose.withOpacity(0.3 + o * 0.7)),
          );
        })),
      ),
    );
  }
}

// -------------------------------------------------------
// MAP SCREEN
// -------------------------------------------------------
class MapScreen extends StatefulWidget {
  const MapScreen({super.key});
  @override
  State<MapScreen> createState() => _MapScreenState();
}

class _MapScreenState extends State<MapScreen> {
  int _activeFilter = 0;
  final _filters = ['All Â· Ø³Ø¨', 'Clinic', 'NGO', 'Pharmacy', 'Risk'];
  final _places = [
    {'icon': Icons.local_hospital_outlined, 'color': kRose, 'bg': const Color(0xFFFDE8ED), 'name': 'DHQ Hospital Faisalabad', 'type': 'Clinic', 'dist': '1.2 km', 'open': true, 'lat': 31.4187, 'lng': 73.0791},
    {'icon': Icons.people_outline, 'color': kSage, 'bg': const Color(0xFFE4F0E8), 'name': 'NRSP Community Center', 'type': 'NGO', 'dist': '3.5 km', 'open': true, 'lat': 31.4350, 'lng': 73.0850},
    {'icon': Icons.medication_outlined, 'color': kGold, 'bg': const Color(0xFFFDF3E0), 'name': 'Al-Shifa Pharmacy', 'type': 'Pharmacy', 'dist': '0.8 km', 'open': true, 'lat': 31.4150, 'lng': 73.0750},
    {'icon': Icons.volunteer_activism_outlined, 'color': kPlumMid, 'bg': const Color(0xFFF3E8F5), 'name': 'Women Welfare Center', 'type': 'NGO', 'dist': '2.1 km', 'open': false, 'lat': 31.4300, 'lng': 73.0900},
  ];

  late GoogleMapController mapController;
  final LatLng _center = const LatLng(31.4187, 73.0791);
  
  void _onMapCreated(GoogleMapController controller) {
    mapController = controller;
  }

  String _searchQuery = '';

  @override
  Widget build(BuildContext context) {
    List filteredPlaces = _activeFilter == 0 
        ? _places 
        : _places.where((p) => p['type'] == _filters[_activeFilter]).toList();

    if (_searchQuery.trim().isNotEmpty) {
      final q = _searchQuery.trim().toLowerCase();
      filteredPlaces = filteredPlaces.where((p) => 
        (p['name'] as String).toLowerCase().contains(q) ||
        (p['type'] as String).toLowerCase().contains(q)
      ).toList();
    }

    Set<Marker> markers = filteredPlaces.map((p) => Marker(
      markerId: MarkerId(p['name'] as String),
      position: LatLng(p['lat'] as double, p['lng'] as double),
      infoWindow: InfoWindow(title: p['name'] as String, snippet: p['type'] as String),
      icon: BitmapDescriptor.defaultMarkerWithHue(
        (p['color'] == kRose) ? BitmapDescriptor.hueRed : 
        (p['color'] == kSage) ? BitmapDescriptor.hueGreen : 
        (p['color'] == kGold) ? BitmapDescriptor.hueOrange : BitmapDescriptor.hueViolet
      ),
    )).toSet();

    return Scaffold(
      backgroundColor: kCream,
      appBar: AppBar(
        backgroundColor: kWhite, elevation: 1,
        leading: IconButton(icon: const Icon(Icons.arrow_back, color: kInk), onPressed: () => Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const HomeScreen()))),
        title: const Text('Resource Map ï¿½ ????', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w700, color: kInk)),
      ),
      body: Column(children: [
        Container(
          color: kWhite, padding: const EdgeInsets.fromLTRB(14, 10, 14, 10),
          child: Row(children: [
            Expanded(
              child: Container(
                decoration: BoxDecoration(color: const Color(0xFFF5F0F3), borderRadius: BorderRadius.circular(12)),
                child: TextField(
                  onChanged: (val) => setState(() => _searchQuery = val),
                  decoration: const InputDecoration(
                    hintText: 'Search clinics, NGOs Â· ØªÙ„Ø§Ø´ Ú©Ø±ÛŒÚº',
                    hintStyle: TextStyle(fontSize: 12, color: kMuted),
                    prefixIcon: Icon(Icons.search, color: kMuted, size: 20),
                    border: InputBorder.none,
                    contentPadding: EdgeInsets.symmetric(horizontal: 14, vertical: 11),
                  ),
                ),
              ),
            ),
            const SizedBox(width: 10),
            GestureDetector(
              onTap: () => FocusScope.of(context).unfocus(),
              child: Container(padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 11),
                  decoration: BoxDecoration(color: kRose, borderRadius: BorderRadius.circular(12)),
                  child: const Text('Go', style: TextStyle(color: kWhite, fontSize: 13, fontWeight: FontWeight.w600))),
            ),
          ]),
        ),
        SizedBox(
          height: 300, width: double.infinity,
          child: GoogleMap(
            onMapCreated: _onMapCreated,
            initialCameraPosition: CameraPosition(target: _center, zoom: 12.5),
            markers: markers,
            myLocationEnabled: true,
            myLocationButtonEnabled: false,
            zoomControlsEnabled: false,
          ),
        ),
        Container(
          color: kWhite, padding: const EdgeInsets.symmetric(vertical: 10),
          child: SingleChildScrollView(
            scrollDirection: Axis.horizontal, padding: const EdgeInsets.symmetric(horizontal: 14),
            child: Row(children: List.generate(_filters.length, (i) {
              bool sel = _activeFilter == i;
              return GestureDetector(
                onTap: () {
                  setState(() => _activeFilter = i);
                  if (_activeFilter != 0 && _filters[_activeFilter] != 'Risk') {
                     final first = _places.firstWhere((p) => p['type'] == _filters[i], orElse: () => _places[0]);
                     mapController.animateCamera(CameraUpdate.newLatLngZoom(LatLng(first['lat'] as double, first['lng'] as double), 14.0));
                  } else {
                     mapController.animateCamera(CameraUpdate.newLatLngZoom(_center, 12.5));
                  }
                },
                child: Container(
                  margin: const EdgeInsets.only(right: 8),
                  padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 7),
                  decoration: BoxDecoration(
                    color: sel ? kRosePale : const Color(0xFFF5F0F3),
                    border: Border.all(color: sel ? kRose : const Color(0xFFE8D9E0)),
                    borderRadius: BorderRadius.circular(20),
                  ),
                  child: Text(_filters[i], style: TextStyle(fontSize: 11, fontWeight: FontWeight.w600, color: sel ? kRose : kMuted)),
                ),
              );
            })),
          ),
        ),
        Expanded(
          child: ListView(padding: const EdgeInsets.all(14), children: [
            Text('Nearby ï¿½ ????? (${filteredPlaces.length} results)', style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w700, color: kPlum)),
            const SizedBox(height: 10),
            ...filteredPlaces.map((p) => Container(
              margin: const EdgeInsets.only(bottom: 10),
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(14),
                  boxShadow: [BoxShadow(color: kPlum.withOpacity(0.06), blurRadius: 8, offset: const Offset(0, 2))]),
              child: Row(children: [
                Container(width: 44, height: 44,
                    decoration: BoxDecoration(color: p['bg'] as Color, borderRadius: BorderRadius.circular(12)),
                    child: Icon(p['icon'] as IconData, color: p['color'] as Color, size: 22)),
                const SizedBox(width: 12),
                Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text(p['name'] as String, style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w700, color: kInk)),
                  const SizedBox(height: 2),
                  Text(p['type'] as String, style: const TextStyle(fontSize: 10, color: kMuted)),
                  const SizedBox(height: 4),
                  Row(children: [
                    Container(padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                        decoration: BoxDecoration(color: const Color(0xFFE4F0E8), borderRadius: BorderRadius.circular(20)),
                        child: Text(p['dist'] as String, style: const TextStyle(fontSize: 10, fontWeight: FontWeight.w700, color: kSage))),
                    const SizedBox(width: 6),
                    Container(padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                        decoration: BoxDecoration(color: (p['open'] as bool) ? const Color(0xFFE4F0E8) : const Color(0xFFFDE8ED), borderRadius: BorderRadius.circular(20)),
                        child: Text((p['open'] as bool) ? 'Open' : 'Closed',
                            style: TextStyle(fontSize: 10, fontWeight: FontWeight.w700, color: (p['open'] as bool) ? kSage : kRose))),
                  ]),
                ])),
                Container(padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
                    decoration: BoxDecoration(color: kRose, borderRadius: BorderRadius.circular(10)),
                    child: const Icon(Icons.directions_rounded, color: kWhite, size: 16)),
              ]),
            )),
          ]),
        ),
      ]),
      bottomNavigationBar: const _BottomNav(activeIndex: 1),
    );
  }
}

// -------------------------------------------------------
// -------------------------------------------------------
// ADMIN DASHBOARD
// -------------------------------------------------------
class AdminDashboard extends StatefulWidget {
  const AdminDashboard({super.key});
  @override
  State<AdminDashboard> createState() => _AdminDashboardState();
}

class _AdminDashboardState extends State<AdminDashboard> {
  final _db = FirebaseDatabase.instance.ref();
  int _userCount = 0;
  int _recordCount = 0;
  int _sosTotal = 0;
  int _sosPending = 0;

  @override
  void initState() {
    super.initState();
    _db.child('users').onValue.listen((event) {
      if (mounted && event.snapshot.value != null) {
        setState(() => _userCount = (event.snapshot.value as Map).length);
      }
    });
    _db.child('field_records').onValue.listen((event) {
      if (mounted && event.snapshot.value != null) {
        setState(() => _recordCount = (event.snapshot.value as Map).length);
      }
    });
    _db.child('sos_alerts').onValue.listen((event) {
      if (mounted && event.snapshot.value != null) {
        final data = event.snapshot.value as Map;
        int pending = 0;
        data.forEach((k, v) { if (v['status'] == 'pending') pending++; });
        setState(() {
          _sosTotal = data.length;
          _sosPending = pending;
        });
      }
    });
  }

  @override
  Widget build(BuildContext context) {
    final bars = [35.0, 50.0, 28.0, 55.0, 40.0, 20.0, 15.0];
    final barDays = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'];

    return Scaffold(
      body: Column(children: [
        Container(
          padding: const EdgeInsets.fromLTRB(18, 48, 18, 18),
          decoration: const BoxDecoration(
            gradient: LinearGradient(colors: [kPlum, Color(0xFF35102E)], begin: Alignment.topLeft, end: Alignment.bottomRight),
          ),
          child: Row(children: [
            IconButton(icon: const Icon(Icons.arrow_back, color: kWhite), onPressed: () => Navigator.pop(context)),
            const SizedBox(width: 4),
            const Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text('NGO Dashboard ï¿½ NRSP', style: TextStyle(color: kWhite, fontSize: 16, fontWeight: FontWeight.w800)),
              Text('HerAid ï¿½ Live Data', style: TextStyle(color: Color(0x80FFFFFF), fontSize: 11)),
            ]),
            const Spacer(),
            Container(width: 36, height: 36,
                decoration: BoxDecoration(color: kWhite.withOpacity(0.15), shape: BoxShape.circle),
                child: const Icon(Icons.notifications_outlined, color: kWhite, size: 18)),
          ]),
        ),
        Expanded(
          child: SingleChildScrollView(
            child: Column(children: [
              Padding(
                padding: const EdgeInsets.all(14),
                child: GridView.count(
                  crossAxisCount: 2, shrinkWrap: true,
                  physics: const NeverScrollableScrollPhysics(),
                  crossAxisSpacing: 10, mainAxisSpacing: 10, childAspectRatio: 1.6,
                  children: [
                    _statCard('$_userCount', 'Registered Users Â· Ø±Ø¬Ø³Ù¹Ø±Úˆ ØµØ§Ø±ÙÛŒÙ†', '? Live', kPlum),
                    _statCard('$_recordCount', 'Field Records Â· ÙÛŒÙ„Úˆ Ø±ÛŒÚ©Ø§Ø±ÚˆØ²', '? Live', kSage),
                    _statCard('$_sosTotal', 'SOS Alerts Â· Ø§ÛŒØ³ Ø§Ùˆ Ø§ÛŒØ³ Ø§Ù„Ø±Ù¹Ø³', '$_sosPending pending', kRose),
                    _statCard('96%', 'Data Synced Â· ÚˆÛŒÙ¹Ø§ Ø³Ù†Ú© ÛÙˆ Ú¯ÛŒØ§', 'Real time', kGold),
                  ],
                ),
              ),
              Container(
                margin: const EdgeInsets.fromLTRB(14, 0, 14, 14),
                padding: const EdgeInsets.all(16),
                decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16),
                    boxShadow: [BoxShadow(color: kPlum.withOpacity(0.06), blurRadius: 8, offset: const Offset(0, 2))]),
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  const Text('Weekly Outreach Â· ÛÙØªÛ ÙˆØ§Ø± Ø±Ø³Ø§Ø¦ÛŒ', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w700, color: kPlum)),
                  const SizedBox(height: 14),
                  SizedBox(
                    height: 80,
                    child: Row(crossAxisAlignment: CrossAxisAlignment.end,
                      children: List.generate(bars.length, (i) => Expanded(
                        child: Padding(padding: const EdgeInsets.symmetric(horizontal: 3),
                          child: Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                            Container(height: bars[i], decoration: BoxDecoration(color: i < 5 ? kRose : const Color(0xFFE8D9E0), borderRadius: BorderRadius.circular(4))),
                            const SizedBox(height: 4),
                            Text(barDays[i], style: const TextStyle(fontSize: 8, color: kMuted)),
                          ]),
                        ),
                      )),
                    ),
                  ),
                ]),
              ),
              Padding(
                padding: const EdgeInsets.fromLTRB(14, 0, 14, 14),
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  const Text('Recent Activity Â· Ø­Ø§Ù„ÛŒÛ Ø³Ø±Ú¯Ø±Ù…ÛŒ', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w700, color: kPlum)),
                  const SizedBox(height: 10),
                  StreamBuilder(
                    stream: _db.child('field_records').orderByChild('savedAt').limitToLast(5).onValue,
                    builder: (context, snapshot) {
                      if (!snapshot.hasData || snapshot.data?.snapshot.value == null) {
                        return const Center(child: Padding(padding: EdgeInsets.all(20), child: CircularProgressIndicator(color: kRose)));
                      }
                      final Map data = snapshot.data!.snapshot.value as Map;
                      var records = data.entries.map((e) => e.value as Map).toList();
                      records.sort((a, b) => (b['savedAt'] ?? '').compareTo(a['savedAt'] ?? ''));

                      return Column(
                        children: records.map((rec) {
                          final p = rec['visitPurpose'] ?? 'Log';
                          final c = p == 'Kit Delivery' ? kRose : p == 'Awareness' ? kSage : kGold;
                          return Container(
                            margin: const EdgeInsets.only(bottom: 8),
                            padding: const EdgeInsets.all(12),
                            decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(12),
                                boxShadow: [BoxShadow(color: kPlum.withOpacity(0.05), blurRadius: 6, offset: const Offset(0, 2))]),
                            child: Row(children: [
                              Container(width: 8, height: 8, decoration: BoxDecoration(color: c, shape: BoxShape.circle)),
                              const SizedBox(width: 10),
                              Expanded(child: Text('${rec['workerName']}: $p @ ${rec['village']}', style: const TextStyle(fontSize: 11, color: kInk))),
                              const Text('Live', style: TextStyle(fontSize: 9, color: kMuted)),
                            ]),
                          );
                        }).toList(),
                      );
                    }
                  ),
                ]),
              ),
              Padding(
                padding: const EdgeInsets.fromLTRB(14, 0, 14, 20),
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  const Text('Module Usage Â· Ù…Ø§ÚˆÛŒÙˆÙ„ Ú©Ø§ Ø§Ø³ØªØ¹Ù…Ø§Ù„', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w700, color: kPlum)),
                  const SizedBox(height: 10),
                  ...[['AI Chat Â· Ø§Û’ Ø¢Ø¦ÛŒ Ú†ÛŒÙ¹', 0.78, kRose], ['Education Â· ØªØ¹Ù„ÛŒÙ…', 0.65, kGold], ['Map Â· Ù†Ù‚Ø´Û', 0.52, kSage], ['Community', 0.41, kPlumMid], ['SMS Support', 0.33, kRoseLight]].map((m) =>
                    Padding(padding: const EdgeInsets.only(bottom: 10), child: Column(children: [
                      Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [
                        Text(m[0] as String, style: const TextStyle(fontSize: 11, color: kInk)),
                        Text('${((m[1] as double) * 100).toInt()}%', style: const TextStyle(fontSize: 11, color: kMuted)),
                      ]),
                      const SizedBox(height: 4),
                      ClipRRect(borderRadius: BorderRadius.circular(4),
                        child: LinearProgressIndicator(value: m[1] as double, backgroundColor: const Color(0xFFE8D9E0),
                            valueColor: AlwaysStoppedAnimation<Color>(m[2] as Color), minHeight: 6)),
                    ]))),
                ]),
              ),
            ]),
          ),
        ),
      ]),
    );
  }

  Widget _statCard(String val, String lbl, String trend, Color color) => Container(
    padding: const EdgeInsets.all(14),
    decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16),
        boxShadow: [BoxShadow(color: kPlum.withOpacity(0.07), blurRadius: 10, offset: const Offset(0, 3))]),
    child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(val, style: TextStyle(fontSize: 24, fontWeight: FontWeight.w800, color: color)),
      const SizedBox(height: 2),
      Text(lbl, style: const TextStyle(fontSize: 10, color: kMuted)),
      const SizedBox(height: 4),
      Text(trend, style: TextStyle(fontSize: 10, fontWeight: FontWeight.w700, color: color)),
    ]),
  );
}

// -------------------------------------------------------
// LEARN SCREEN
// -------------------------------------------------------
class LearnScreen extends StatefulWidget {
  const LearnScreen({super.key});
  @override
  State<LearnScreen> createState() => _LearnScreenState();
}

class _LearnScreenState extends State<LearnScreen> {
  final _db = FirebaseDatabase.instance.ref();
  
  @override
  void initState() {
    super.initState();
    _db.child('learn_content/module2').update({
      'imageAsset': 'assets/images/spinach.png', 'stepImages': 'assets/images/spinach.png,assets/images/meat.png,assets/images/lentils.png,assets/images/eggs.png,assets/images/pomegranate.png,assets/images/dates.png',
      'content': 'Eating iron-rich foods is crucial during menstruation to replenish blood loss and prevent fatigue.\n\n• Spinach (Palak · ????): High in iron and magnesium to reduce cramps.\n• Meat (Gosht · ????): Provides easily absorbable heme-iron.\n• Beans & Lentils (Daal · ?????): Excellent plant-based protein and iron.\n• Eggs (Anday · ????): Packed with protein and iron.\n• Pomegranate (Anaar · ????): Increases blood flow and boosts immunity.\n• Dates (Khajoor · ?????): Sweet energy booster packed with natural iron.\n• Liver (Kaleji · ?????): A powerhouse of iron, helping you recover.\n• Jaggery (Gur · ??): A traditional sweet remedy to reduce cramps and replenish iron.'
    });
    _seedDataIfEmpty();
  }

  Future<void> _seedDataIfEmpty() async {
    final snap = await _db.child('learn_content').get();
    if (!snap.exists || (snap.value as Map).isEmpty) {
      await _db.child('learn_content').set({
        'module1': {
          'titleEn': 'Safe Pad Disposal', 'titleUr': 'Ù…Ø­ÙÙˆØ¸ Ù¾ÛŒÚˆ Ù¹Ú¾Ú©Ø§Ù†Û’ Ù„Ú¯Ø§Ù†Ø§',
          'sub': '2 min read', 'iconCode': Icons.health_and_safety_outlined.codePoint,
          'colorVal': kRose.value, 'bgVal': 0xFFFDE8ED,
          'content': 'Proper disposal of sanitary pads is essential for the environment and health. Wrap the used pad in newspaper or its wrapper, and throw it in a dustbin. Never flush it down the toilet.|(Ù…Ø­ÛŒØ· Ø§ÙˆØ± ØµØ­Øª Ú©Û’ Ù„ÛŒÛ’ Ø³ÛŒÙ†ÛŒÙ¹Ø±ÛŒ Ù¾ÛŒÚˆØ² Ú©Ùˆ Ù…Ø­ÙÙˆØ¸ Ø·Ø±ÛŒÙ‚Û’ Ø³Û’ Ù¹Ú¾Ú©Ø§Ù†Û’ Ù„Ú¯Ø§Ù†Ø§ Ø¶Ø±ÙˆØ±ÛŒ ÛÛ’Û” Ø§Ø³ØªØ¹Ù…Ø§Ù„ Ø´Ø¯Û Ù¾ÛŒÚˆ Ú©Ùˆ Ø§Ø®Ø¨Ø§Ø± ÛŒØ§ Ø§Ø³ Ú©Û’ ØºÙ„Ø§Ù Ù…ÛŒÚº Ù„Ù¾ÛŒÙ¹ Ú©Ø± Ú©ÙˆÚ‘Û’ Ø¯Ø§Ù† Ù…ÛŒÚº Ù¾Ú¾ÛŒÙ†Ú©ÛŒÚºÛ” Ø§Ø³Û’ Ú©Ø¨Ú¾ÛŒ Ø¨Ú¾ÛŒ Ù¹ÙˆØ§Ø¦Ù„Ù¹ Ù…ÛŒÚº ÙÙ„Ø´ Ù†Û Ú©Ø±ÛŒÚºÛ”)'
        },
        'module2': {
          'titleEn': 'Iron-rich Foods', 'titleUr': 'Ø¢Ø¦Ø±Ù† Ø³Û’ Ø¨Ú¾Ø±Ù¾ÙˆØ± ØºØ°Ø§Ø¦ÛŒÚº',
          'sub': '3 min video', 'iconCode': Icons.eco_outlined.codePoint,
          'colorVal': kSage.value, 'bgVal': 0xFFE4F0E8,
          'imageAsset': 'assets/images/spinach.png', 'stepImages': 'assets/images/spinach.png,assets/images/meat.png,assets/images/lentils.png,assets/images/eggs.png,assets/images/pomegranate.png,assets/images/dates.png',
          'content': 'Eating iron-rich foods is crucial during menstruation to replenish blood loss and prevent fatigue.\n\n• Spinach (Palak · ????): High in iron and magnesium to reduce cramps.\n• Meat (Gosht · ????): Provides easily absorbable heme-iron.\n• Beans & Lentils (Daal · ?????): Excellent plant-based protein and iron.\n• Eggs (Anday · ????): Packed with protein and iron.\n• Pomegranate (Anaar · ????): Increases blood flow and boosts immunity.\n• Dates (Khajoor · ?????): Sweet energy booster packed with natural iron.\n• Liver (Kaleji · ?????): A powerhouse of iron, helping you recover.\n• Jaggery (Gur · ??): A traditional sweet remedy to reduce cramps and replenish iron.'
        },
        'module3': {
          'titleEn': 'Menstrual Hygiene', 'titleUr': 'Ú†Ú©Ø± Ú©ÛŒ ØªØ±ØªÛŒØ¨Ø§Øª',
          'sub': '5 min read', 'iconCode': Icons.clean_hands_outlined.codePoint,
          'colorVal': kPlumMid.value, 'bgVal': 0xFFF3E8F5,
          'content': 'Change your menstrual pad every 4 to 6 hours. Wash the genital area with clean water and dry it properly. Avoid using harsh soaps.|(Ø§Ù¾Ù†Ø§ Ù…ÛŒÙ†Ø³Ù¹Ø±ÙˆØ¦Ù„ Ù¾ÛŒÚˆ ÛØ± 4 Ø³Û’ 6 Ú¯Ú¾Ù†Ù¹Û’ Ø¨Ø¹Ø¯ ØªØ¨Ø¯ÛŒÙ„ Ú©Ø±ÛŒÚºÛ” Ù…Ø®ØµÙˆØµ Ø§Ø¹Ø¶Ø§Ø¡ Ú©Ùˆ ØµØ§Ù Ù¾Ø§Ù†ÛŒ Ø³Û’ Ø¯Ú¾ÙˆØ¦ÛŒÚº Ø§ÙˆØ± Ø§Ú†Ú¾ÛŒ Ø·Ø±Ø­ Ø®Ø´Ú© Ú©Ø±ÛŒÚºÛ” Ø³Ø®Øª ØµØ§Ø¨Ù† Ú©Û’ Ø§Ø³ØªØ¹Ù…Ø§Ù„ Ø³Û’ Ú¯Ø±ÛŒØ² Ú©Ø±ÛŒÚºÛ”)'
        },
        'module4': {
          'titleEn': 'Mental Health', 'titleUr': 'Ø°ÛÙ†ÛŒ ØµØ­Øª',
          'sub': 'Audio guide', 'iconCode': Icons.psychology_outlined.codePoint,
          'colorVal': kGold.value, 'bgVal': 0xFFFDF3E0,
          'content': 'Taking care of your mental well-being is as important as physical health. Practice deep breathing, talk to someone you trust, and assure yourself that taking rest is okay.|(Ø¢Ù¾ Ú©ÛŒ Ø°ÛÙ†ÛŒ ØµØ­Øª Ú©Ø§ Ø®ÛŒØ§Ù„ Ø±Ú©Ú¾Ù†Ø§ Ø¨Ú¾ÛŒ Ø¬Ø³Ù…Ø§Ù†ÛŒ ØµØ­Øª Ø¬ØªÙ†Ø§ ÛÛŒ Ø¶Ø±ÙˆØ±ÛŒ ÛÛ’Û” Ú¯ÛØ±ÛŒ Ø³Ø§Ù†Ø³ Ù„ÛŒÙ†Û’ Ú©ÛŒ Ù…Ø´Ù‚ Ú©Ø±ÛŒÚºØŒ Ú©Ø³ÛŒ Ø¨Ú¾Ø±ÙˆØ³Û Ù…Ù†Ø¯ Ø´Ø®Øµ Ø³Û’ Ø¨Ø§Øª Ú©Ø±ÛŒÚº Ø§ÙˆØ± Ø®ÙˆØ¯ Ú©Ùˆ ÛŒÙ‚ÛŒÙ† Ø¯Ù„Ø§Ø¦ÛŒÚº Ú©Û Ø¢Ø±Ø§Ù… Ú©Ø±Ù†Ø§ Ø¨Ø§Ù„Ú©Ù„ Ù¹Ú¾ÛŒÚ© ÛÛ’Û”)'
        },
      });
    }
  }

  int _filterIndex = 0;
  final List<String> _filters = ['All', 'Hygiene', 'Nutrition'];
  String _searchQuery = '';

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      appBar: AppBar(
        backgroundColor: kWhite, elevation: 0,
        title: const Text('Learn Â· Ø³ÛŒÚ©Ú¾ÛŒÚº', style: TextStyle(fontSize: 18, fontWeight: FontWeight.w800, color: kInk)),
        actions: [
          IconButton(icon: const Icon(Icons.notifications_outlined, color: kGold), onPressed: () {}),
        ],
      ),
      body: Column(
        children: [
          Container(
            color: kWhite,
            child: Column(children: [
              Padding(
                padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                child: TextField(
                  onChanged: (v) => setState(() => _searchQuery = v),
                  decoration: InputDecoration(
                    hintText: '????? ???? ???? ï¿½ Search topics',
                    hintStyle: const TextStyle(color: kMuted, fontSize: 12),
                    prefixIcon: const Icon(Icons.search, color: kPlum),
                    filled: true,
                    fillColor: const Color(0xFFF5F0F3),
                    border: OutlineInputBorder(borderRadius: BorderRadius.circular(20), borderSide: BorderSide.none),
                    contentPadding: const EdgeInsets.symmetric(horizontal: 14, vertical: 12),
                  ),
                ),
              ),
              SingleChildScrollView(
                scrollDirection: Axis.horizontal,
                padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                child: Row(
                  children: List.generate(_filters.length, (i) {
                    bool sel = _filterIndex == i;
                    return GestureDetector(
                      onTap: () => setState(() => _filterIndex = i),
                      child: Container(
                        margin: const EdgeInsets.only(right: 8),
                        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                        decoration: BoxDecoration(
                          color: sel ? kRosePale : kWhite,
                          border: Border.all(color: sel ? kRose : const Color(0xFFE8D9E0)),
                          borderRadius: BorderRadius.circular(20),
                        ),
                        child: Row(children: [
                          if (i == 0) const Icon(Icons.star_rounded, color: kRose, size: 14),
                          if (i == 0) const SizedBox(width: 4),
                          Text(_filters[i], style: TextStyle(fontSize: 11, fontWeight: FontWeight.w700, color: sel ? kRose : kMuted)),
                        ]),
                      ),
                    );
                  }),
                ),
              ),
              const SizedBox(height: 8),
            ]),
          ),
          Expanded(
            child: Builder(
              builder: (context) {
                final Map data = {
                  'module1': {
                    'titleEn': 'Safe Pad Disposal', 'titleUr': 'Ù…Ø­ÙÙˆØ¸ Ù¾ÛŒÚˆ Ù¹Ú¾Ú©Ø§Ù†Û’ Ù„Ú¯Ø§Ù†Ø§',
                    'sub': '2 min read', 'iconCode': Icons.health_and_safety_outlined.codePoint,
                    'colorVal': kRose.value, 'bgVal': 0xFFFDE8ED,
                    'content': 'Proper disposal of sanitary pads is essential for the environment and health. Wrap the used pad in newspaper or its wrapper, and throw it in a dustbin. Never flush it down the toilet.|(Ù…Ø­ÛŒØ· Ø§ÙˆØ± ØµØ­Øª Ú©Û’ Ù„ÛŒÛ’ Ø³ÛŒÙ†ÛŒÙ¹Ø±ÛŒ Ù¾ÛŒÚˆØ² Ú©Ùˆ Ù…Ø­ÙÙˆØ¸ Ø·Ø±ÛŒÙ‚Û’ Ø³Û’ Ù¹Ú¾Ú©Ø§Ù†Û’ Ù„Ú¯Ø§Ù†Ø§ Ø¶Ø±ÙˆØ±ÛŒ ÛÛ’Û” Ø§Ø³ØªØ¹Ù…Ø§Ù„ Ø´Ø¯Û Ù¾ÛŒÚˆ Ú©Ùˆ Ø§Ø®Ø¨Ø§Ø± ÛŒØ§ Ø§Ø³ Ú©Û’ ØºÙ„Ø§Ù Ù…ÛŒÚº Ù„Ù¾ÛŒÙ¹ Ú©Ø± Ú©ÙˆÚ‘Û’ Ø¯Ø§Ù† Ù…ÛŒÚº Ù¾Ú¾ÛŒÙ†Ú©ÛŒÚºÛ” Ø§Ø³Û’ Ú©Ø¨Ú¾ÛŒ Ø¨Ú¾ÛŒ Ù¹ÙˆØ§Ø¦Ù„Ù¹ Ù…ÛŒÚº ÙÙ„Ø´ Ù†Û Ú©Ø±ÛŒÚºÛ”)'
                  },
                  'module2': {
                    'titleEn': 'Iron-rich Foods', 'titleUr': 'Ø¢Ø¦Ø±Ù† Ø³Û’ Ø¨Ú¾Ø±Ù¾ÙˆØ± ØºØ°Ø§Ø¦ÛŒÚº',
                    'sub': '3 min video', 'iconCode': Icons.eco_outlined.codePoint,
                    'colorVal': kSage.value, 'bgVal': 0xFFE4F0E8,
                    'imageAsset': 'assets/images/spinach.png', 'stepImages': 'assets/images/spinach.png,assets/images/meat.png,assets/images/lentils.png,assets/images/eggs.png,assets/images/pomegranate.png,assets/images/dates.png',
                    'content': 'Eating iron-rich foods is crucial during menstruation to replenish blood loss and prevent fatigue.\n\n• Spinach (Palak · ????): High in iron and magnesium to reduce cramps.\n• Meat (Gosht · ????): Provides easily absorbable heme-iron.\n• Beans & Lentils (Daal · ?????): Excellent plant-based protein and iron.\n• Eggs (Anday · ????): Packed with protein and iron.\n• Pomegranate (Anaar · ????): Increases blood flow and boosts immunity.\n• Dates (Khajoor · ?????): Sweet energy booster packed with natural iron.\n• Liver (Kaleji · ?????): A powerhouse of iron, helping you recover.\n• Jaggery (Gur · ??): A traditional sweet remedy to reduce cramps and replenish iron.'
                  },
                  'module3': {
                    'titleEn': 'Menstrual Hygiene', 'titleUr': 'Ú†Ú©Ø± Ú©ÛŒ ØªØ±ØªÛŒØ¨Ø§Øª',
                    'sub': '5 min read', 'iconCode': Icons.clean_hands_outlined.codePoint,
                    'colorVal': kPlumMid.value, 'bgVal': 0xFFF3E8F5,
                    'content': 'Change your menstrual pad every 4 to 6 hours. Wash the genital area with clean water and dry it properly. Avoid using harsh soaps.|(Ø§Ù¾Ù†Ø§ Ù…ÛŒÙ†Ø³Ù¹Ø±ÙˆØ¦Ù„ Ù¾ÛŒÚˆ ÛØ± 4 Ø³Û’ 6 Ú¯Ú¾Ù†Ù¹Û’ Ø¨Ø¹Ø¯ ØªØ¨Ø¯ÛŒÙ„ Ú©Ø±ÛŒÚºÛ” Ù…Ø®ØµÙˆØµ Ø§Ø¹Ø¶Ø§Ø¡ Ú©Ùˆ ØµØ§Ù Ù¾Ø§Ù†ÛŒ Ø³Û’ Ø¯Ú¾ÙˆØ¦ÛŒÚº Ø§ÙˆØ± Ø§Ú†Ú¾ÛŒ Ø·Ø±Ø­ Ø®Ø´Ú© Ú©Ø±ÛŒÚºÛ” Ø³Ø®Øª ØµØ§Ø¨Ù† Ú©Û’ Ø§Ø³ØªØ¹Ù…Ø§Ù„ Ø³Û’ Ú¯Ø±ÛŒØ² Ú©Ø±ÛŒÚºÛ”)'
                  },
                  'module4': {
                    'titleEn': 'Mental Health', 'titleUr': 'Ø°ÛÙ†ÛŒ ØµØ­Øª',
                    'sub': 'Audio guide', 'iconCode': Icons.psychology_outlined.codePoint,
                    'colorVal': kGold.value, 'bgVal': 0xFFFDF3E0,
                    'content': 'Taking care of your mental well-being is as important as physical health. Practice deep breathing, talk to someone you trust, and assure yourself that taking rest is okay.|(Ø¢Ù¾ Ú©ÛŒ Ø°ÛÙ†ÛŒ ØµØ­Øª Ú©Ø§ Ø®ÛŒØ§Ù„ Ø±Ú©Ú¾Ù†Ø§ Ø¨Ú¾ÛŒ Ø¬Ø³Ù…Ø§Ù†ÛŒ ØµØ­Øª Ø¬ØªÙ†Ø§ ÛÛŒ Ø¶Ø±ÙˆØ±ÛŒ ÛÛ’Û” Ú¯ÛØ±ÛŒ Ø³Ø§Ù†Ø³ Ù„ÛŒÙ†Û’ Ú©ÛŒ Ù…Ø´Ù‚ Ú©Ø±ÛŒÚºØŒ Ú©Ø³ÛŒ Ø¨Ú¾Ø±ÙˆØ³Û Ù…Ù†Ø¯ Ø´Ø®Øµ Ø³Û’ Ø¨Ø§Øª Ú©Ø±ÛŒÚº Ø§ÙˆØ± Ø®ÙˆØ¯ Ú©Ùˆ ÛŒÙ‚ÛŒÙ† Ø¯Ù„Ø§Ø¦ÛŒÚº Ú©Û Ø¢Ø±Ø§Ù… Ú©Ø±Ù†Ø§ Ø¨Ø§Ù„Ú©Ù„ Ù¹Ú¾ÛŒÚ© ÛÛ’Û”)'
                  },
                };
                final items = data.values.toList();
                
                return ListView(
                  padding: const EdgeInsets.only(bottom: 20),
                  children: [
                    const Padding(
                      padding: EdgeInsets.fromLTRB(16, 16, 16, 8),
                      child: Text('Featured ï¿½ ???', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w800, color: kPlum)),
                    ),
                    Container(
                      margin: const EdgeInsets.symmetric(horizontal: 16),
                      padding: const EdgeInsets.all(18),
                      decoration: BoxDecoration(
                        gradient: const LinearGradient(colors: [kPlum, Color(0xFF35102E)], begin: Alignment.topLeft, end: Alignment.bottomRight),
                        borderRadius: BorderRadius.circular(20),
                      ),
                      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Container(
                          padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                          decoration: BoxDecoration(color: kRose, borderRadius: BorderRadius.circular(4)),
                          child: const Text('NEW Â· Ù†ÛŒØ§', style: TextStyle(color: kWhite, fontSize: 8, fontWeight: FontWeight.w800, letterSpacing: 1)),
                        ),
                        const SizedBox(height: 12),
                        const Text('Understanding Your\nMenstrual Cycle', style: TextStyle(color: kWhite, fontSize: 18, height: 1.2, fontWeight: FontWeight.w800)),
                        const SizedBox(height: 4),
                        const Text('Ø¢Ø¬ Ú©ÛŒØ³Ø§ Ù…Ø­Ø³ÙˆØ³ Ú©Ø±Ø±ÛÛŒ ÛÛŒÚº?', style: TextStyle(color: Color(0x99FFFFFF), fontSize: 12)),
                        const SizedBox(height: 14),
                        const Row(children: [
                          Icon(Icons.access_time, color: kWhite, size: 12), SizedBox(width: 4),
                          Text('5 min read', style: TextStyle(color: kWhite, fontSize: 10)),
                          SizedBox(width: 12),
                          Icon(Icons.volume_up, color: kWhite, size: 12), SizedBox(width: 4),
                          Text('Audio', style: TextStyle(color: kWhite, fontSize: 10)),
                          SizedBox(width: 12),
                          Icon(Icons.auto_awesome, color: kWhite, size: 12), SizedBox(width: 4),
                          Text('Icons', style: TextStyle(color: kWhite, fontSize: 10)),
                        ]),
                        const SizedBox(height: 14),
                        Container(
                          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                          decoration: BoxDecoration(color: kRose, borderRadius: BorderRadius.circular(24)),
                          child: const Row(mainAxisSize: MainAxisSize.min, children: [
                            Text('Start Â· Ø´Ø±ÙˆØ¹ Ú©Ø±ÛŒÚº', style: TextStyle(color: kWhite, fontSize: 11, fontWeight: FontWeight.w800)),
                            SizedBox(width: 6),
                            Icon(Icons.play_arrow_rounded, color: kWhite, size: 14),
                          ]),
                        ),
                      ]),
                    ),
                    const Padding(
                      padding: EdgeInsets.fromLTRB(16, 20, 16, 8),
                      child: Text('Recommended Â· ØªØ¬ÙˆÛŒØ² Ú©Ø±Ø¯Û', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w800, color: kPlum)),
                    ),
                    ...items.map((e) {
                      final titleEn = e['titleEn'] ?? '';
                      if (_searchQuery.isNotEmpty && !titleEn.toLowerCase().contains(_searchQuery.toLowerCase())) return const SizedBox();
                      
                      final color = Color(e['colorVal'] ?? kRose.value);
                      final bg = Color(e['bgVal'] ?? 0xFFFDE8ED);
                      final icon = IconData(e['iconCode'] ?? Icons.article.codePoint, fontFamily: 'MaterialIcons');
                      
                      String type = 'READ'; 
                      double prog = 0.0;
                      if (titleEn.contains('Food')) { type = 'READ'; prog = 0.50; }
                      else if (titleEn.contains('Health')) { type = 'AUDIO'; prog = 0.0; }
                      else if (titleEn.contains('Safe')) prog = 0.30;
                      
                      return GestureDetector(
                        onTap: () {
                          if (type == 'VIDEO') {
                            Navigator.push(context, MaterialPageRoute(builder: (_) => VideoLessonScreen(titleEn: titleEn, titleUr: e['titleUr'] ?? '')));
                          } else if (type == 'AUDIO') {
                            Navigator.push(context, MaterialPageRoute(builder: (_) => AudioLessonScreen(titleEn: titleEn, titleUr: e['titleUr'] ?? '')));
                          } else {
                            Navigator.push(context, MaterialPageRoute(builder: (_) => ArticleDetailScreen(
                              titleEn: titleEn, titleUr: e['titleUr'] ?? '', content: e['content'] ?? '',
                              iconColor: color, bg: bg, icon: icon, imageAsset: e['imageAsset'] as String?, stepImages: e['stepImages'] as String?,
                            )));
                          }
                        },
                        child: Padding(
                          padding: const EdgeInsets.symmetric(horizontal: 16),
                          child: _eduCardFull(icon, bg, color, titleEn, e['titleUr'] ?? '', e['sub'] ?? '', prog, type),
                        )
                      );
                    }),
                  ],
                );
              }
            ),
          ),
        ],
      ),
      bottomNavigationBar: const _BottomNav(activeIndex: 3),
    );
  }

  Widget _eduCardFull(IconData icon, Color thumbBg, Color iconColor, String titleEn, String titleUr, String sub, double progress, String type) {
    final tColor = type == 'VIDEO' ? kRose : type == 'AUDIO' ? kSage : kGold;
    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.all(12),
      decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16),
          boxShadow: [BoxShadow(color: kPlum.withOpacity(0.04), blurRadius: 6, offset: const Offset(0, 2))]),
      child: Row(children: [
        Container(width: 50, height: 50,
            decoration: BoxDecoration(color: thumbBg, borderRadius: BorderRadius.circular(14)),
            child: Icon(icon, color: iconColor, size: 24)),
        const SizedBox(width: 14),
        Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Text(titleEn, style: const TextStyle(fontSize: 13, fontWeight: FontWeight.w800, color: kInk)),
          Text(titleUr, style: const TextStyle(fontSize: 11, fontWeight: FontWeight.w600, color: kPlumMid)),
          const SizedBox(height: 6),
          Row(children: [
            const Icon(Icons.access_time, size: 10, color: kMuted),
            const SizedBox(width: 4),
            Text(sub.split(' ')[0] + ' min', style: const TextStyle(fontSize: 9, color: kMuted)),
            const SizedBox(width: 8),
            Container(
              padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
              decoration: BoxDecoration(color: tColor.withOpacity(0.1), borderRadius: BorderRadius.circular(4)),
              child: Text(type, style: TextStyle(fontSize: 7, fontWeight: FontWeight.w800, color: tColor, letterSpacing: 0.5)),
            ),
          ])
        ])),
        if (progress > 0) SizedBox(width: 32, height: 32, child: Stack(
          alignment: Alignment.center,
          children: [
            CircularProgressIndicator(value: progress, color: kRose, backgroundColor: kRosePale, strokeWidth: 2.5),
            Text('${(progress*100).toInt()}%', style: const TextStyle(fontSize: 8, fontWeight: FontWeight.w800, color: kRose)),
          ],
        )),
      ]),
    );
  }
}

class ArticleDetailScreen extends StatelessWidget {
  final String titleEn, titleUr, content;
  final Color iconColor, bg;
  final IconData icon;
  final String? imageAsset;
  final String categoryBadge;
  final bool hasAudio;
  final String? stepImages;

  const ArticleDetailScreen({super.key, required this.titleEn, required this.titleUr, required this.content, required this.iconColor, required this.bg, required this.icon, this.imageAsset, this.categoryBadge = 'HYGIENE', this.hasAudio = true, this.stepImages});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      appBar: AppBar(
        backgroundColor: bg, elevation: 0,
        leading: IconButton(icon: const Icon(Icons.arrow_back, color: kInk), onPressed: () => Navigator.pop(context)),
        actions: [IconButton(icon: const Icon(Icons.edit_note_rounded, color: kInk), onPressed: () {})],
      ),
      body: Stack(
        children: [
          SingleChildScrollView(
            padding: const EdgeInsets.only(bottom: 110),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Container(
                width: double.infinity, padding: const EdgeInsets.only(bottom: 30),
                decoration: BoxDecoration(color: bg, borderRadius: const BorderRadius.only(bottomLeft: Radius.circular(30), bottomRight: Radius.circular(30))),
                child: Column(children: [
                   if (imageAsset != null) Image.asset(imageAsset!, height: 120, fit: BoxFit.contain)
                   else Icon(icon, color: iconColor, size: 80),
                ]),
              ),
              Padding(
                padding: const EdgeInsets.all(20),
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Row(children: [
                    Text(categoryBadge, style: TextStyle(color: iconColor, fontSize: 10, fontWeight: FontWeight.w800, letterSpacing: 1)),
                    const SizedBox(width: 12),
                    const Text('ICONS AVAILABLE', style: TextStyle(color: Colors.blueAccent, fontSize: 10, fontWeight: FontWeight.w800, letterSpacing: 1)),
                  ]),
                  const SizedBox(height: 12),
                  Text(titleEn, style: const TextStyle(fontSize: 24, fontWeight: FontWeight.w900, color: kPlum)),
                  const SizedBox(height: 4),
                  Text(titleUr, style: const TextStyle(fontSize: 16, fontWeight: FontWeight.w700, color: kPlumMid)),
                  const SizedBox(height: 14),
                  Row(children: [
                    const Icon(Icons.menu_book, size: 12, color: kMuted), const SizedBox(width: 4),
                    const Text('2 min read', style: TextStyle(fontSize: 11, color: kMuted)),
                    const SizedBox(width: 14),
                    const Icon(Icons.star_outline, size: 12, color: kMuted), const SizedBox(width: 4),
                    const Text('Beginner', style: TextStyle(fontSize: 11, color: kMuted)),
                    const SizedBox(width: 14),
                    if (hasAudio) const Icon(Icons.volume_up, size: 12, color: kMuted), if (hasAudio) const SizedBox(width: 4),
                    if (hasAudio) const Text('Audio', style: TextStyle(fontSize: 11, color: kMuted)),
                  ]),
                  const SizedBox(height: 24),
                  Container(
                    padding: const EdgeInsets.all(16),
                    decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16), border: Border.all(color: kRose.withOpacity(0.3))),
                    child: Row(children: [
                      Container(width: 40, height: 40, decoration: const BoxDecoration(color: kRosePale, shape: BoxShape.circle), child: const Icon(Icons.play_arrow_rounded, color: kRose)),
                      const SizedBox(width: 16),
                      const Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Text('Listen in Urdu Â· Ø§Ø±Ø¯Ùˆ Ù…ÛŒÚº Ø³Ù†ÛŒÚº', style: TextStyle(fontSize: 13, fontWeight: FontWeight.w800, color: kRose)),
                        Text('Tap to hear this article read aloud', style: TextStyle(fontSize: 10, color: kMuted)),
                      ])),
                      const Icon(Icons.graphic_eq, color: kRose, size: 20),
                    ]),
                  ),
                  const SizedBox(height: 24),
                  const Text('Why it matters Â· ÛŒÛ Ú©ÛŒÙˆÚº Ø¶Ø±ÙˆØ±ÛŒ ÛÛ’:', style: TextStyle(fontSize: 14, fontWeight: FontWeight.w800, color: kPlum)),
                  const SizedBox(height: 10),
                  Text(content.split('|').first, style: const TextStyle(fontSize: 14, height: 1.6, color: kInk)),
                  if (content.contains('|')) ...[
                    const SizedBox(height: 24),
                    const Text('Top Foods & Benefits Â· Ø§ÛÙ… ØºØ°Ø§Ø¦ÛŒÚº Ø§ÙˆØ± ÙÙˆØ§Ø¦Ø¯:', style: TextStyle(fontSize: 14, fontWeight: FontWeight.w800, color: kPlum)),
                    const SizedBox(height: 14),
                    ...content.split('|').skip(1).toList().asMap().entries.map((e) => Padding(
                      padding: const EdgeInsets.only(bottom: 20),
                      child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        if (stepImages == null || stepImages!.split(',').length <= e.key)
                          Container(
                            width: 28, height: 28, margin: const EdgeInsets.only(top: 2),
                            decoration: const BoxDecoration(color: kRose, shape: BoxShape.circle),
                            child: Center(child: Text('${e.key + 1}', style: const TextStyle(color: kWhite, fontSize: 12, fontWeight: FontWeight.w800))),
                          )
                        else
                          ClipRRect(borderRadius: BorderRadius.circular(10), child: Image.asset(stepImages!.split(',')[e.key], width: 60, height: 60, fit: BoxFit.cover)),
                        const SizedBox(width: 16),
                        Expanded(child: Text(e.value.trim(), style: const TextStyle(fontSize: 14, height: 1.5, color: kInk))),
                      ]),
                    )),
                  ],
                ]),
              ),
            ]),
          ),
          Positioned(bottom: 0, left: 0, right: 0, child: Container(
            padding: const EdgeInsets.fromLTRB(20, 16, 20, 30),
            decoration: const BoxDecoration(color: kPlum, borderRadius: BorderRadius.only(topLeft: Radius.circular(24), topRight: Radius.circular(24))),
            child: Row(children: [
              Container(width: 40, height: 40, decoration: BoxDecoration(color: kWhite.withOpacity(0.15), borderRadius: BorderRadius.circular(10)), child: const Icon(Icons.check_box_outlined, color: kWhite)),
              const SizedBox(width: 14),
              const Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text('Test your knowledge!', style: TextStyle(color: kWhite, fontSize: 13, fontWeight: FontWeight.w800)),
                Text('3 quick questions · جلدی سوالات', style: TextStyle(color: Color(0x99FFFFFF), fontSize: 11)),
              ])),
              GestureDetector(
                onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => QuizScreen(title: titleEn))),
                child: Container(
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
                  decoration: BoxDecoration(color: kRose, borderRadius: BorderRadius.circular(20)),
                  child: const Text('Take Quiz', style: TextStyle(color: kWhite, fontSize: 12, fontWeight: FontWeight.w800)),
                ),
              ),
            ]),
          )),
        ],
      ),
    );
  }
}

class VideoLessonScreen extends StatelessWidget {
  final String titleEn, titleUr;
  const VideoLessonScreen({super.key, required this.titleEn, required this.titleUr});
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      body: Column(children: [
        Container(
          width: double.infinity, height: 280, color: const Color(0xFF1A1A1A),
          child: SafeArea(child: Column(children: [
            Row(children: [
              IconButton(icon: const Icon(Icons.arrow_back, color: kWhite), onPressed: () => Navigator.pop(context)),
              const Spacer(),
              const Padding(padding: EdgeInsets.only(right: 16), child: Text('720p', style: TextStyle(color: kWhite, fontSize: 10, fontWeight: FontWeight.w800))),
            ]),
            const Spacer(),
            Container(width: 60, height: 60, decoration: const BoxDecoration(color: kRose, shape: BoxShape.circle), child: const Icon(Icons.play_arrow_rounded, color: kWhite, size: 36)),
            const Spacer(),
            Padding(padding: const EdgeInsets.all(16), child: Row(children: [
              const Text('1:03', style: TextStyle(color: kWhite, fontSize: 10)),
              Expanded(child: Slider(value: 0.3, activeColor: kRose, inactiveColor: kWhite.withOpacity(0.3), onChanged: (v) {})),
              const Text('3:00', style: TextStyle(color: kWhite, fontSize: 10)),
              const SizedBox(width: 10),
              const Icon(Icons.fullscreen, color: kWhite, size: 18),
            ])),
          ])),
        ),
        Container(
          padding: const EdgeInsets.symmetric(vertical: 12, horizontal: 20),
          decoration: BoxDecoration(color: kWhite, border: Border(bottom: BorderSide(color: Colors.grey[200]!))),
          child: Row(children: [
            const Text('Audio:', style: TextStyle(fontSize: 12, color: kMuted)),
            const SizedBox(width: 10),
            Container(padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4), decoration: BoxDecoration(color: kRosePale, border: Border.all(color: kRose, width: 1.5), borderRadius: BorderRadius.circular(12)), child: const Text('????', style: TextStyle(color: kRose, fontSize: 11, fontWeight: FontWeight.w700))),
            const SizedBox(width: 8),
            const Text('English', style: TextStyle(fontSize: 11, color: kMuted, fontWeight: FontWeight.w600)),
            const SizedBox(width: 12),
            const Text('Ø¢Ø¬ Ú©ÛŒØ³Ø§ Ù…Ø­Ø³ÙˆØ³ Ú©Ø±Ø±ÛÛŒ ÛÛŒÚº?', style: TextStyle(fontSize: 11, color: kMuted, fontWeight: FontWeight.w600)),
            const Spacer(),
            const Text('CC', style: TextStyle(fontSize: 14, fontWeight: FontWeight.w800, color: kInk)),
          ]),
        ),
        Expanded(child: ListView(
          padding: const EdgeInsets.all(20),
          children: [
            Text(titleEn, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w900, color: kPlum)),
            const SizedBox(height: 4),
            Text(titleUr, style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w700, color: kPlumMid)),
            const SizedBox(height: 12),
            const Row(children: [
              Icon(Icons.access_time, size: 12, color: kMuted), SizedBox(width: 4), Text('3 min', style: TextStyle(fontSize: 11, color: kMuted)),
              SizedBox(width: 14),
              Icon(Icons.remove_red_eye_outlined, size: 12, color: kMuted), SizedBox(width: 4), Text('12k views', style: TextStyle(fontSize: 11, color: kMuted)),
              SizedBox(width: 14),
              Icon(Icons.star_outline, size: 12, color: kMuted), SizedBox(width: 4), Text('Beginner', style: TextStyle(fontSize: 11, color: kMuted)),
            ]),
            const SizedBox(height: 24),
            const Text('Chapters Â· Ø¨Ø§Ø¨ :', style: TextStyle(fontSize: 14, fontWeight: FontWeight.w800, color: kPlum)),
            const SizedBox(height: 16),
            _chapterRow(true, 'Why iron matters Â· Ø¢Ø¦Ø±Ù† Ú©ÛŒÙˆÚº Ø¶Ø±ÙˆØ±ÛŒ ÛÛ’', '0:45'),
            _chapterRow(false, 'Best food sources Â· Ø¨ÛØªØ±ÛŒÙ† ØºØ°Ø§Ø¦ÛŒÚº', '1:20', isPlaying: true),
            _chapterRow(false, 'Simple recipes Â· Ø³Ø§Ø¯Û ØºØ°Ø§Ø¦ÛŒÚº', '0:55'),
          ],
        )),
      ]),
    );
  }

  Widget _chapterRow(bool done, String title, String time, {bool isPlaying = false}) {
    return Padding(
      padding: const EdgeInsets.only(bottom: 20),
      child: Row(children: [
        Container(
          width: 28, height: 28,
          decoration: BoxDecoration(color: isPlaying ? kRosePale : (done ? const Color(0xFFE4F0E8) : const Color(0xFFF5F0F3)), shape: BoxShape.circle),
          child: Icon(isPlaying ? Icons.play_arrow_rounded : (done ? Icons.check : Icons.lock_outline), size: 16, color: isPlaying ? kRose : (done ? kSage : kMuted)),
        ),
        const SizedBox(width: 16),
        Expanded(child: Text(title, style: TextStyle(fontSize: 13, fontWeight: isPlaying ? FontWeight.w800 : FontWeight.w600, color: isPlaying ? kRose : kInk))),
        Text(time, style: const TextStyle(fontSize: 11, color: kMuted)),
      ]),
    );
  }
}

class AudioLessonScreen extends StatelessWidget {
  final String titleEn, titleUr;
  const AudioLessonScreen({super.key, required this.titleEn, required this.titleUr});
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      body: Column(children: [
        Container(
          width: double.infinity, padding: const EdgeInsets.fromLTRB(16, 48, 16, 30),
          decoration: const BoxDecoration(color: Color(0xFF2D7A50), borderRadius: BorderRadius.only(bottomLeft: Radius.circular(30), bottomRight: Radius.circular(30))),
          child: Column(children: [
            Row(children: [
              IconButton(icon: const Icon(Icons.arrow_back, color: kWhite), onPressed: () => Navigator.pop(context)),
            ]),
            const SizedBox(height: 10),
            Container(width: 80, height: 80, decoration: const BoxDecoration(color: kRosePale, shape: BoxShape.circle), child: const Icon(Icons.psychology, color: kRose, size: 50)),
            const SizedBox(height: 20),
            Text(titleEn, style: const TextStyle(color: kWhite, fontSize: 20, fontWeight: FontWeight.w900), textAlign: TextAlign.center),
            const SizedBox(height: 6),
            Text(titleUr, style: const TextStyle(color: Color(0x99FFFFFF), fontSize: 13), textAlign: TextAlign.center),
            const SizedBox(height: 30),
            Row(mainAxisAlignment: MainAxisAlignment.center, children: List.generate(20, (i) {
              double h = [10.0, 15.0, 25.0, 15.0, 30.0, 40.0, 20.0, 10.0, 35.0, 45.0, 25.0, 15.0, 10.0, 20.0, 30.0, 15.0, 10.0, 5.0, 10.0, 15.0][i];
              return Container(width: 6, height: h, margin: const EdgeInsets.symmetric(horizontal: 2), decoration: BoxDecoration(color: i < 8 ? kRose : kWhite.withOpacity(0.3), borderRadius: BorderRadius.circular(4)));
            })),
            const SizedBox(height: 14), 
            const Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [
              Text('2:10', style: TextStyle(color: kWhite, fontSize: 10)),
              Text('5:00', style: TextStyle(color: kWhite, fontSize: 10)),
            ]),
            const SizedBox(height: 20),
            Row(mainAxisAlignment: MainAxisAlignment.spaceEvenly, children: [
              const Text('1x', style: TextStyle(color: kWhite, fontSize: 14, fontWeight: FontWeight.w800)),
              const Icon(Icons.skip_previous_rounded, color: kWhite, size: 32),
              Container(width: 60, height: 60, decoration: const BoxDecoration(color: kWhite, shape: BoxShape.circle), child: const Icon(Icons.pause_rounded, color: Color(0xFF2D7A50), size: 36)),
              const Icon(Icons.skip_next_rounded, color: kWhite, size: 32),
              const Icon(Icons.edit_note_rounded, color: kWhite, size: 24),
            ]),
          ]),
        ),
        Expanded(child: ListView(
          padding: const EdgeInsets.all(24),
          children: const [
            Text('TRANSCRIPT Â· Ù†Ù‚Ù„:', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w800, color: kMuted, letterSpacing: 1)),
            SizedBox(height: 20),
            Text('Ø¢Ø¬ Ú©ÛŒØ³Ø§ Ù…Ø­Ø³ÙˆØ³ Ú©Ø±Ø±ÛÛŒ ÛÛŒÚº?', style: TextStyle(fontSize: 14, color: kRose, fontWeight: FontWeight.w700), textAlign: TextAlign.right),
            SizedBox(height: 8),
            Text('Mood changes during your period are completely normal and are caused by hormonal shifts in your body.', style: TextStyle(fontSize: 14, color: kInk, height: 1.6)),
            SizedBox(height: 24),
            Text('It is important to rest, eat well, and talk to someone you trust if you feel overwhelmed or anxious.', style: TextStyle(fontSize: 16, color: Color(0xFF2D7A50), fontWeight: FontWeight.w900, height: 1.6)),
            SizedBox(height: 24),
            Text('Remember that you are not alone ï¿½ millions of women experience the same feelings every month.', style: TextStyle(fontSize: 14, color: kMuted, height: 1.6)),
          ],
        )),
      ]),
    );
  }
}

class QuizScreen extends StatefulWidget {
  final String title;
  const QuizScreen({super.key, required this.title});
  @override
  State<QuizScreen> createState() => _QuizScreenState();
}

class _QuizScreenState extends State<QuizScreen> {
  int _current = 1;
  int _selectedOption = -1;
  bool _answered = false;

  void _submitAnswer() {
    if (_answered) {
      if (_current < 5) {
        setState(() { _current++; _selectedOption = -1; _answered = false; });
      } else {
        Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const QuizCompletionScreen()));
      }
    } else {
      if (_selectedOption != -1) setState(() => _answered = true);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      appBar: AppBar(backgroundColor: kWhite, elevation: 0, leading: IconButton(icon: const Icon(Icons.arrow_back, color: kInk), onPressed: () => Navigator.pop(context))),
      body: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Container(
          padding: const EdgeInsets.all(20), decoration: BoxDecoration(color: kWhite, border: Border(bottom: BorderSide(color: Colors.grey[200]!))),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Row(children: [
              Expanded(child: ClipRRect(borderRadius: BorderRadius.circular(4), child: LinearProgressIndicator(value: _current / 5.0, backgroundColor: kRosePale, color: kRose, minHeight: 8))),
              const SizedBox(width: 16),
              Text('$_current / 5', style: const TextStyle(fontWeight: FontWeight.w800, color: kMuted, fontSize: 13)),
            ]),
            const SizedBox(height: 24),
            Text('${widget.title} Quiz', style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w900, color: kPlum)),
            const SizedBox(height: 4),
            const Text('Ø¢Ø¬ Ú©ÛŒØ³Ø§ Ù…Ø­Ø³ÙˆØ³ Ú©Ø±Ø±ÛÛŒ ÛÛŒÚº?', style: TextStyle(fontSize: 14, fontWeight: FontWeight.w700, color: kPlumMid)),
          ]),
        ),
        Expanded(child: SingleChildScrollView(
          padding: const EdgeInsets.all(20),
          child: Column(children: [
            Container(width: 50, height: 50, decoration: const BoxDecoration(color: Color(0xFFF0F0F0), shape: BoxShape.circle), child: const Icon(Icons.delete_outline, color: kInk)),
            const SizedBox(height: 16),
            const Text('Where should you dispose of\na used menstrual pad?', style: TextStyle(fontSize: 18, fontWeight: FontWeight.w900, color: kPlum, height: 1.3), textAlign: TextAlign.center),
            const SizedBox(height: 8),
            const Text('Ø¢Ø¬ Ú©ÛŒØ³Ø§ Ù…Ø­Ø³ÙˆØ³ Ú©Ø±Ø±ÛÛŒ ÛÛŒÚº?', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w700, color: kPlumMid), textAlign: TextAlign.center),
            const SizedBox(height: 32),
            _option(0, 'A', 'In a covered dustbin', '??? ??? ???? ??? ???', isCorrect: true),
            _option(1, 'B', 'In the toilet / drain', '??? ?????? ???', isCorrect: false),
            _option(2, 'C', 'In open ground outside', '???? ???? ??', isCorrect: false),
            
            if (_answered) Container(
              margin: const EdgeInsets.only(top: 24), padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(color: kSage.withOpacity(0.1), borderRadius: BorderRadius.circular(16), border: Border.all(color: kSage)),
              child: const Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Icon(Icons.lightbulb_outline, color: kSage, size: 24),
                SizedBox(width: 12),
                Expanded(child: Text('Correct! Always use a covered bin. Throwing in drains causes blockage and spreads infection to others.', style: TextStyle(color: Color(0xFF2D7A50), fontSize: 13, height: 1.5, fontWeight: FontWeight.w700))),
              ]),
            ),
          ]),
        )),
        Container(
          padding: const EdgeInsets.fromLTRB(20, 16, 20, 30),
          decoration: BoxDecoration(color: kWhite, boxShadow: [BoxShadow(color: kPlum.withOpacity(0.05), blurRadius: 10, offset: const Offset(0, -4))]),
          child: Row(children: [
            Container(padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12), decoration: BoxDecoration(color: kSage.withOpacity(0.1), borderRadius: BorderRadius.circular(12)), child: const Column(mainAxisSize: MainAxisSize.min, children: [Icon(Icons.volume_up, color: kSage, size: 20), SizedBox(height: 2), Text('Hear\nanswer', style: TextStyle(color: kSage, fontSize: 10, fontWeight: FontWeight.w800, height: 1.1), textAlign: TextAlign.center)])),
            const SizedBox(width: 16),
            Expanded(child: GestureDetector(
              onTap: _submitAnswer,
              child: Container(
                padding: const EdgeInsets.symmetric(vertical: 18),
                decoration: BoxDecoration(color: _selectedOption != -1 ? kRose : kRosePale, borderRadius: BorderRadius.circular(16)),
                child: Row(mainAxisAlignment: MainAxisAlignment.center, children: [
                  Text(_answered ? (_current == 5 ? 'Complete Quiz' : 'Next Question') : 'Check Answer', style: const TextStyle(color: kWhite, fontSize: 15, fontWeight: FontWeight.w900)),
                  const SizedBox(width: 8),
                  const Icon(Icons.arrow_forward_rounded, color: kWhite, size: 18),
                ]),
              ),
            )),
          ]),
        ),
      ]),
    );
  }

  Widget _option(int idx, String letter, String en, String ur, {required bool isCorrect}) {
    bool sel = _selectedOption == idx;
    Color border = const Color(0xFFE8D9E0);
    Color bg = kWhite;
    Widget? icon;

    if (_answered) {
      if (isCorrect) { border = kSage; bg = kSage.withOpacity(0.05); icon = Container(padding: const EdgeInsets.all(2), decoration: const BoxDecoration(color: kSage, shape: BoxShape.rectangle), child: const Icon(Icons.check, color: kWhite, size: 12)); }
      else if (sel && !isCorrect) { border = kRose; bg = kRosePale; icon = Container(padding: const EdgeInsets.all(2), decoration: const BoxDecoration(color: kRose, shape: BoxShape.rectangle), child: const Icon(Icons.close, color: kWhite, size: 12)); }
    } else {
      if (sel) { border = kRose; bg = kRosePale; }
    }

    return GestureDetector(
      onTap: () { if (!_answered) setState(() => _selectedOption = idx); },
      child: Container(
        margin: const EdgeInsets.only(bottom: 12), padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
        decoration: BoxDecoration(color: bg, border: Border.all(color: border, width: 2), borderRadius: BorderRadius.circular(16)),
        child: Row(children: [
          Container(width: 32, height: 32, decoration: BoxDecoration(color: sel && !_answered ? kRose : const Color(0xFFF5F0F3), shape: BoxShape.circle), child: Center(child: Text(letter, style: TextStyle(color: sel && !_answered ? kWhite : kMuted, fontWeight: FontWeight.w800)))),
          const SizedBox(width: 16),
          Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(en, style: TextStyle(fontSize: 14, fontWeight: sel ? FontWeight.w800 : FontWeight.w600, color: kInk)),
            Text(ur, style: TextStyle(fontSize: 12, fontWeight: FontWeight.w600, color: kPlumMid)),
          ])),
          if (icon != null) icon,
        ]),
      ),
    );
  }
}

class QuizCompletionScreen extends StatelessWidget {
  const QuizCompletionScreen({super.key});
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFF2E1A29),
      appBar: AppBar(backgroundColor: Colors.transparent, elevation: 0, leading: IconButton(icon: const Icon(Icons.close, color: kWhite), onPressed: () => Navigator.of(context).popUntil((route) => route.isFirst))),
      body: SafeArea(child: Padding(
        padding: const EdgeInsets.all(20),
        child: Column(crossAxisAlignment: CrossAxisAlignment.center, children: [
          const SizedBox(height: 20),
          const Icon(Icons.emoji_events, color: kGold, size: 100),
          const SizedBox(height: 20),
          const Text('Shabash! ï¿½ ?????!', style: TextStyle(color: kWhite, fontSize: 32, fontWeight: FontWeight.w900)),
          const SizedBox(height: 6),
          const Text('Ø¢Ø¬ Ú©ÛŒØ³Ø§ Ù…Ø­Ø³ÙˆØ³ Ú©Ø±Ø±ÛÛŒ ÛÛŒÚº?', style: TextStyle(color: Color(0x99FFFFFF), fontSize: 16, fontWeight: FontWeight.w600)),
          const Spacer(),
          Container(
            width: 140, height: 140, decoration: BoxDecoration(shape: BoxShape.circle, border: Border.all(color: kRose.withOpacity(0.3), width: 2)),
            child: Stack(alignment: Alignment.center, children: [
              const SizedBox(width: 120, height: 120, child: CircularProgressIndicator(value: 0.8, color: kRose, strokeWidth: 4, backgroundColor: Colors.transparent)),
              Column(mainAxisSize: MainAxisSize.min, children: const [
                Text('4/5', style: TextStyle(color: kWhite, fontSize: 36, fontWeight: FontWeight.w900)),
                Text('Score', style: TextStyle(color: kRose, fontSize: 14, fontWeight: FontWeight.w800)),
              ]),
            ]),
          ),
          const Spacer(),
          Row(mainAxisAlignment: MainAxisAlignment.spaceEvenly, children: [
            _badge(Icons.shield, 'Hygiene', 'Expert'),
            _badge(Icons.star, 'First', 'Quiz'),
            _badge(Icons.local_fire_department, '3 Day', 'Streak'),
          ]),
          const Spacer(),
          GestureDetector(
            onTap: () => Navigator.of(context).popUntil((route) => route.isFirst),
            child: Container(
              width: double.infinity, padding: const EdgeInsets.symmetric(vertical: 18),
              decoration: BoxDecoration(color: kRose, borderRadius: BorderRadius.circular(16)),
              child: const Row(mainAxisAlignment: MainAxisAlignment.center, children: [
                Text('Next Lesson', style: TextStyle(color: kWhite, fontSize: 15, fontWeight: FontWeight.w900)),
                SizedBox(width: 8), Icon(Icons.arrow_forward_rounded, color: kWhite, size: 18),
              ]),
            ),
          ),
          const SizedBox(height: 12),
          Container(
            width: double.infinity, padding: const EdgeInsets.symmetric(vertical: 18),
            decoration: BoxDecoration(border: Border.all(color: kWhite.withOpacity(0.2), width: 2), borderRadius: BorderRadius.circular(16)),
            child: const Row(mainAxisAlignment: MainAxisAlignment.center, children: [
              Icon(Icons.replay, color: kWhite, size: 18), SizedBox(width: 8),
              Text('Review Answers', style: TextStyle(color: kWhite, fontSize: 15, fontWeight: FontWeight.w900)),
            ]),
          ),
          const SizedBox(height: 24),
          const Text('??????? ??? ???? ???? ï¿½ Share with community', style: TextStyle(color: Color(0x99FFFFFF), fontSize: 12)),
        ]),
      )),
    );
  }

  Widget _badge(IconData icon, String top, String bot) => Column(children: [
    Container(width: 60, height: 60, decoration: BoxDecoration(color: kWhite.withOpacity(0.05), border: Border.all(color: kWhite.withOpacity(0.1)), borderRadius: BorderRadius.circular(16)), child: Icon(icon, color: kGold, size: 30)),
    const SizedBox(height: 8),
    Text(top, style: const TextStyle(color: kWhite, fontSize: 11, fontWeight: FontWeight.w800)),
    Text(bot, style: const TextStyle(color: Color(0x99FFFFFF), fontSize: 11)),
  ]);
}

// -------------------------------------------------------
// ME SCREEN (PROFILE)
// -------------------------------------------------------
class MeScreen extends StatefulWidget {
  const MeScreen({super.key});
  @override
  State<MeScreen> createState() => _MeScreenState();
}

class _MeScreenState extends State<MeScreen> {
  final _auth = FirebaseAuth.instance;
  final _db = FirebaseDatabase.instance.ref();
  bool _notifications = true;
  bool _offline = false;

  @override
  Widget build(BuildContext context) {
    final uid = _auth.currentUser?.uid;
    return Scaffold(
      backgroundColor: kCream,
      body: StreamBuilder(
        stream: uid != null ? _db.child('users/$uid').onValue : const Stream.empty(),
        builder: (context, snapshot) {
          String name = 'Nusrat Jahan';
          String village = 'Faisalabad';
          String joined = '2026-03-24';
          if (snapshot.hasData && snapshot.data!.snapshot.value != null) {
            final data = snapshot.data!.snapshot.value as Map;
            name = data['name'] ?? name;
            village = data['village'] ?? village;
          }
          
          return ListView(
            padding: const EdgeInsets.only(bottom: 40),
            children: [
              Container(
                padding: const EdgeInsets.fromLTRB(20, 60, 20, 20),
                decoration: const BoxDecoration(
                  color: kPlum,
                  borderRadius: BorderRadius.only(bottomLeft: Radius.circular(24), bottomRight: Radius.circular(24)),
                ),
                child: Column(children: [
                   Row(children: [
                     GestureDetector(
                       onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const EditProfileScreen())),
                       child: Container(width: 70, height: 70, decoration: BoxDecoration(color: kWhite.withOpacity(0.15), shape: BoxShape.circle, border: Border.all(color: kWhite.withOpacity(0.3))), child: const Icon(Icons.person, color: kWhite, size: 36))
                     ),
                     const SizedBox(width: 16),
                     Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                       Text(name, style: const TextStyle(color: kWhite, fontSize: 22, fontWeight: FontWeight.w900)),
                       Row(children: [
                         const Icon(Icons.location_on, color: kGold, size: 12),
                         const SizedBox(width: 4),
                         Text(village, style: const TextStyle(color: Color(0xCCFFFFFF), fontSize: 13)),
                       ]),
                       const SizedBox(height: 4),
                       Text('Joined: $joined', style: const TextStyle(color: Color(0x80FFFFFF), fontSize: 11)),
                     ])),
                     IconButton(icon: Container(padding: const EdgeInsets.all(6), decoration: BoxDecoration(color: kWhite.withOpacity(0.1), shape: BoxShape.circle), child: const Icon(Icons.edit, color: kGold, size: 16)), onPressed: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const EditProfileScreen()))),
                   ]),
                   const SizedBox(height: 24),
                   Row(mainAxisAlignment: MainAxisAlignment.spaceEvenly, children: [
                     _statBlock('7', 'Lessons'),
                     Container(width: 1, height: 30, color: kWhite.withOpacity(0.2)),
                     _statBlock('3', 'Streak', icon: Icons.local_fire_department, iconColor: kGold),
                     Container(width: 1, height: 30, color: kWhite.withOpacity(0.2)),
                     _statBlock('4', 'Badges'),
                   ]),
                ]),
              ),
              const SizedBox(height: 20),
              Padding(
                padding: const EdgeInsets.symmetric(horizontal: 20),
                child: Container(
                  padding: const EdgeInsets.all(16),
                  decoration: BoxDecoration(color: kWhite, border: Border.all(color: kRosePale, width: 2), borderRadius: BorderRadius.circular(16)),
                  child: Row(children: [
                    Container(width: 40, height: 40, decoration: const BoxDecoration(color: kRosePale, shape: BoxShape.circle), child: const Icon(Icons.spa, color: kRose, size: 20)),
                    const SizedBox(width: 16),
                    const Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                      Text('My Cycle Â· Ù…ÛŒØ±Ø§ Ú†Ú©Ø±', style: TextStyle(fontWeight: FontWeight.w800, color: kPlum)),
                      SizedBox(height: 2),
                      Text('Day 14 - Next period in 14 days', style: TextStyle(fontSize: 12, color: kMuted)),
                    ])),
                    const Text('Edit ï¿½', style: TextStyle(color: kRose, fontSize: 12, fontWeight: FontWeight.w700)),
                  ]),
                ),
              ),
              const SizedBox(height: 24),
              _secTitle('ACCOUNT Â· Ø§Ú©Ø§Ø¤Ù†Ù¹'),
              _tile(Icons.language, 'Language', '????', 'English / Urdu', 'Interface language', onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const LanguageScreen()))),
              _tile(Icons.bar_chart, 'My Progress', 'Ù…ÛŒØ±ÛŒ ØªØ±Ù‚ÛŒ', '', 'Lessons, badges, streak', onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const MyProgressScreen()))),
              GestureDetector(
                onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const CycleTrackerScreen())),
                child: _tile(Icons.calendar_month, 'Cycle Settings', 'Ú†Ú©Ø± Ú©ÛŒ ØªØ±ØªÛŒØ¨Ø§Øª', '', 'Period dates, length'),
              ),
              
              const SizedBox(height: 24),
              _secTitle('APP Â· Ø§ÛŒÙ¾'),
              _tile(Icons.notifications_outlined, 'Notifications', '???????', '', 'Reminders, alerts', sw: _notifications, onSw: (v)=>setState(()=>_notifications=v)),
              _tile(Icons.lock_outline, 'Privacy', '?????????', '', 'Data & security', onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const PrivacyScreen()))),
              _tile(Icons.download_for_offline, 'Offline Mode', '?? ????', '', 'Download for offline use', sw: _offline, onSw: (v)=>setState(()=>_offline=v)),

              const SizedBox(height: 24),
              _secTitle('SUPPORT Â· Ù…Ø¯Ø¯'),
              _tile(Icons.support_agent, 'Help Center', '???? ?? ??????', '', 'FAQs, guidance, helplines', onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const HelpSupportScreen()))),
              _tile(Icons.phone_in_talk, 'Contact NGO', '?????', '', 'NRSP helpline', onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const ContactNgoScreen()))),
              _tile(Icons.info_outline, 'About MSS', '????? ???? ???', 'Version 1.0.0', '', onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const AboutMssScreen()))),

              const SizedBox(height: 32),
              GestureDetector(
                onTap: () async {
                  await FirebaseAuth.instance.signOut();
                  if (context.mounted) Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const SplashScreen()));
                },
                child: Container(
                  margin: const EdgeInsets.symmetric(horizontal: 20),
                  padding: const EdgeInsets.symmetric(vertical: 16),
                  decoration: BoxDecoration(color: kRosePale.withOpacity(0.5), borderRadius: BorderRadius.circular(16), border: Border.all(color: kRose.withOpacity(0.5), width: 1.5)),
                  child: const Row(mainAxisAlignment: MainAxisAlignment.center, children: [
                    Text('Logout Â· Ù„Ø§Ú¯ Ø¢Ø¤Ù¹', style: TextStyle(color: kRose, fontSize: 15, fontWeight: FontWeight.w900)),
                    SizedBox(width: 8),
                    Icon(Icons.logout, color: kRose, size: 20),
                  ]),
                ),
              ),
            ],
          );
        }
      ),
      bottomNavigationBar: const _BottomNav(activeIndex: 4),
    );
  }

  Widget _statBlock(String val, String label, {IconData? icon, Color? iconColor}) {
    return Column(children: [
      if (icon != null) Icon(icon, color: iconColor, size: 16),
      if (icon == null) Text(val, style: const TextStyle(color: kWhite, fontSize: 20, fontWeight: FontWeight.w900, height: 1.1)),
      if (icon != null) Text(val, style: const TextStyle(color: kWhite, fontSize: 18, fontWeight: FontWeight.w900, height: 1.1)),
      Text(label, style: const TextStyle(color: Color(0x99FFFFFF), fontSize: 11)),
    ]);
  }

  Widget _secTitle(String title) {
    return Padding(padding: const EdgeInsets.fromLTRB(20, 0, 20, 8), child: Text(title, style: const TextStyle(fontSize: 10, fontWeight: FontWeight.w800, color: kMuted, letterSpacing: 1)));
  }

  Widget _tile(IconData icon, String en, String ur, String trailText, String sub, {bool? sw, Function(bool)? onSw, VoidCallback? onTap}) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        margin: const EdgeInsets.only(bottom: 8, left: 20, right: 20),
        padding: const EdgeInsets.all(16),
        decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16), boxShadow: [BoxShadow(color: kPlum.withOpacity(0.04), blurRadius: 10, offset: const Offset(0, 4))]),
        child: Row(children: [
          Container(width: 44, height: 44, decoration: const BoxDecoration(color: kCream, shape: BoxShape.circle), child: Icon(icon, color: kPlumMid, size: 22)),
          const SizedBox(width: 16),
          Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Row(children: [Text(en, style: const TextStyle(fontWeight: FontWeight.w800, color: kInk)), const SizedBox(width: 6), Text(ur, style: const TextStyle(fontSize: 11, fontWeight: FontWeight.w600, color: kPlumMid))]),
            if (sub.isNotEmpty) ...[const SizedBox(height: 2), Text(sub, style: const TextStyle(fontSize: 11, color: kMuted))],
          ])),
          if (trailText.isNotEmpty) Text(trailText, style: const TextStyle(fontSize: 11, fontWeight: FontWeight.w600, color: kPlumMid)),
          if (sw != null) Switch(value: sw, activeColor: kWhite, activeTrackColor: kSage, onChanged: onSw),
          if (trailText.isEmpty && sw == null) const Icon(Icons.arrow_forward_ios, size: 14, color: kMuted),
        ]),
      ),
    );
  }
}

class EditProfileScreen extends StatefulWidget {
  const EditProfileScreen({super.key});
  @override
  State<EditProfileScreen> createState() => _EditProfileScreenState();
}

class _EditProfileScreenState extends State<EditProfileScreen> {
  int _litLevel = 1;
  final _nameCtrl = TextEditingController(text: 'Nusrat Jahan');
  final _ageCtrl = TextEditingController(text: '22');
  final _villageCtrl = TextEditingController(text: 'Faisalabad');
  final _phoneCtrl = TextEditingController(text: '+92 300 1234567');
  final _emergCtrl = TextEditingController(text: '+92 XXX XXXXXXX');

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      appBar: AppBar(backgroundColor: kWhite, elevation: 0, leading: IconButton(icon: const Icon(Icons.arrow_back, color: kInk), onPressed: () => Navigator.pop(context))),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(24),
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Row(children: [
            const Expanded(child: Text('Edit Profile Â· Ù¾Ø±ÙˆÙØ§Ø¦Ù„ Ù…ÛŒÚº ØªØ±Ù…ÛŒÙ… Ú©Ø±ÛŒÚº', style: TextStyle(fontSize: 22, fontWeight: FontWeight.w900, color: kPlum))),
            Container(padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8), decoration: BoxDecoration(color: kRose, borderRadius: BorderRadius.circular(12)), child: const Text('Save', style: TextStyle(color: kWhite, fontWeight: FontWeight.w800))),
          ]),
          const SizedBox(height: 32),
          Center(child: Column(children: [
            Stack(alignment: Alignment.bottomRight, children: [
              Container(width: 90, height: 90, decoration: BoxDecoration(color: const Color(0xFFE8D9E0), shape: BoxShape.circle, border: Border.all(color: kRose, width: 2)), child: const Icon(Icons.person, color: kPlum, size: 50)),
              Container(padding: const EdgeInsets.all(6), decoration: const BoxDecoration(color: kRose, shape: BoxShape.circle), child: const Icon(Icons.camera_alt, color: kWhite, size: 16)),
            ]),
            const SizedBox(height: 8),
            const Text('Tap to change photo Â· ØªØµÙˆÛŒØ± ØªØ¨Ø¯ÛŒÙ„ Ú©Ø±Ù†Û’ Ú©Û’ Ù„ÛŒÛ’ ØªÚ¾Ù¾ØªÚ¾Ù¾Ø§Ø¦ÛŒÚº', style: TextStyle(color: kMuted, fontSize: 11)),
          ])),
          const SizedBox(height: 32),
          _inputLabel('FULL NAME Â· Ù¾ÙˆØ±Ø§ Ù†Ø§Ù…'), _textField(_nameCtrl),
          const SizedBox(height: 16),
          Row(children: [
            Expanded(flex: 1, child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [_inputLabel('AGE Â· Ø¹Ù…Ø±'), _textField(_ageCtrl)])),
            const SizedBox(width: 16),
            Expanded(flex: 2, child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [_inputLabel('VILLAGE Â· Ú¯Ø§Ø¤Úº'), _textField(_villageCtrl)])),
          ]),
          const SizedBox(height: 16),
          _inputLabel('PHONE (SMS alerts) Â· ÙÙˆÙ†'), _textField(_phoneCtrl),
          const SizedBox(height: 24),
          _inputLabel('LITERACY LEVEL Â· Ø®ÙˆØ§Ù†Ø¯Ú¯ÛŒ Ú©ÛŒ Ø³Ø·Ø­'),
          Row(children: [
            _litBox(0, Icons.image_outlined, 'Icons only'), const SizedBox(width: 8),
            _litBox(1, Icons.font_download_outlined, 'Basic\nread'), const SizedBox(width: 8),
            _litBox(2, Icons.article_outlined, 'Full text'),
          ]),
          const SizedBox(height: 24),
          _inputLabel('EMERGENCY CONTACT Â· ÛÙ†Ú¯Ø§Ù…ÛŒ Ø±Ø§Ø¨Ø·Û'), _textField(_emergCtrl),
          const SizedBox(height: 32),
          Container(
            padding: const EdgeInsets.all(16), decoration: BoxDecoration(color: kSage.withOpacity(0.1), borderRadius: BorderRadius.circular(16)),
            child: Row(children: [
              const Icon(Icons.lock, color: kSage, size: 24),
              const SizedBox(width: 12),
              const Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text('Your data is stored securely and never shared without permission.', style: TextStyle(color: Color(0xFF2D7A50), fontSize: 12, fontWeight: FontWeight.w700)),
                Text('Ø¢Ø¬ Ú©ÛŒØ³Ø§ Ù…Ø­Ø³ÙˆØ³ Ú©Ø±Ø±ÛÛŒ ÛÛŒÚº?', style: TextStyle(color: Color(0xFF2D7A50), fontSize: 11, fontWeight: FontWeight.w600)),
              ])),
            ]),
          ),
        ]),
      ),
    );
  }
  Widget _inputLabel(String text) => Padding(padding: const EdgeInsets.only(bottom: 8), child: Text(text, style: const TextStyle(fontSize: 10, fontWeight: FontWeight.w800, color: kMuted, letterSpacing: 1)));
  Widget _textField(TextEditingController ctrl) => TextField(controller: ctrl, style: const TextStyle(fontWeight: FontWeight.w600, color: kInk), decoration: InputDecoration(filled: true, fillColor: kWhite, enabledBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: kRosePale, width: 2)), focusedBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: kRose, width: 2)), contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14)));
  Widget _litBox(int idx, IconData icon, String label) {
    bool sel = _litLevel == idx;
    return Expanded(child: GestureDetector(
      onTap: () => setState(()=>_litLevel=idx),
      child: Container(
        padding: const EdgeInsets.symmetric(vertical: 12),
        decoration: BoxDecoration(color: sel ? kRosePale : kWhite, border: Border.all(color: sel ? kRose : kRosePale, width: 2), borderRadius: BorderRadius.circular(12)),
        child: Column(children: [
          Icon(icon, color: sel ? kRose : kMuted, size: 24),
          const SizedBox(height: 4),
          Text(label, style: TextStyle(color: sel ? kRose : kMuted, fontSize: 10, fontWeight: FontWeight.w700), textAlign: TextAlign.center),
        ]),
      ),
    ));
  }
}

class LanguageScreen extends StatefulWidget {
  const LanguageScreen({super.key});
  @override
  State<LanguageScreen> createState() => _LanguageScreenState();
}

class _LanguageScreenState extends State<LanguageScreen> {
  int _lang = 0;
  bool _voiceIn = true;
  bool _tts = true;
  bool _slow = false;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      appBar: AppBar(backgroundColor: kWhite, elevation: 0, leading: IconButton(icon: const Icon(Icons.arrow_back, color: kInk), onPressed: () => Navigator.pop(context)), title: const Text('Language Â· Ø²Ø¨Ø§Ù†', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: kInk))),
      body: ListView(
        padding: const EdgeInsets.all(24),
        children: [
          const Text('CHOOSE LANGUAGE Â· Ø²Ø¨Ø§Ù† Ù…Ù†ØªØ®Ø¨ Ú©Ø±ÛŒÚº', style: TextStyle(fontSize: 10, fontWeight: FontWeight.w800, color: kMuted, letterSpacing: 1)),
          const SizedBox(height: 16),
          _langBox(0, 'PK', 'Urdu + English', '???? + ???????'),
          _langBox(1, 'GB', 'English Only', '??? ???????'),
          const SizedBox(height: 32),
          const Text('VOICE PREFERENCES Â· Ø¢ÙˆØ§Ø² Ú©ÛŒ ØªØ±Ø¬ÛŒØ­Ø§Øª', style: TextStyle(fontSize: 10, fontWeight: FontWeight.w800, color: kMuted, letterSpacing: 1)),
          const SizedBox(height: 16),
          _prefBox(Icons.mic_none, 'Voice Input Language', 'Speak in Urdu / urdoo mein bolein', _voiceIn, (v) => setState(()=>_voiceIn=v)),
          _prefBox(Icons.volume_up, 'Read content aloud (TTS)', '???? ?? ????? ???? ??? ?????', _tts, (v) => setState(()=>_tts=v)),
          _prefBox(Icons.speed, 'Slow speech speed', 'For easier understanding', _slow, (v) => setState(()=>_slow=v)),
        ],
      ),
    );
  }
  Widget _langBox(int idx, String flag, String en, String ur) {
    bool sel = _lang == idx;
    return GestureDetector(
      onTap: () => setState(()=>_lang=idx),
      child: Container(
        margin: const EdgeInsets.only(bottom: 12), padding: const EdgeInsets.all(16),
        decoration: BoxDecoration(color: kWhite, border: Border.all(color: sel ? kRose : const Color(0xFFE8D9E0), width: 2), borderRadius: BorderRadius.circular(16)),
        child: Row(children: [
          Container(width: 40, height: 40, decoration: BoxDecoration(color: kCream, borderRadius: BorderRadius.circular(8)), child: Center(child: Text(flag, style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w900)))),
          const SizedBox(width: 16),
          Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(en, style: const TextStyle(fontWeight: FontWeight.w800, color: kInk)),
            Text(ur, style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w600, color: kPlumMid)),
          ])),
          if (sel) const Icon(Icons.check_circle, color: kRose, size: 24) else const Icon(Icons.circle_outlined, color: kMuted, size: 24),
        ]),
      ),
    );
  }
  Widget _prefBox(IconData icon, String title, String sub, bool val, Function(bool) onChanged) {
    return Container(
      margin: const EdgeInsets.only(bottom: 12), padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16)),
      child: Row(children: [
        Icon(icon, color: kPlumMid, size: 24),
        const SizedBox(width: 16),
        Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [Text(title, style: const TextStyle(fontWeight: FontWeight.w800, color: kInk)), Text(sub, style: const TextStyle(fontSize: 11, color: kMuted))])),
        Switch(value: val, onChanged: onChanged, activeColor: kWhite, activeTrackColor: kSage),
      ]),
    );
  }
}

class MyProgressScreen extends StatefulWidget {
  const MyProgressScreen({super.key});
  @override
  State<MyProgressScreen> createState() => _MyProgressScreenState();
}

class _MyProgressScreenState extends State<MyProgressScreen> {
  final _auth = FirebaseAuth.instance;
  final _db = FirebaseDatabase.instance.ref();

  int _asInt(dynamic value, int fallback) {
    if (value is int) return value;
    if (value is num) return value.round();
    return int.tryParse(value?.toString() ?? '') ?? fallback;
  }

  double _asDouble(dynamic value, double fallback) {
    if (value is double) return value;
    if (value is num) return value.toDouble();
    return double.tryParse(value?.toString() ?? '') ?? fallback;
  }

  Map<String, dynamic> _defaultProgress() {
    return {
      'month': 'March 2026',
      'streakDays': 3,
      'lessonsDone': 7,
      'quizzesPassed': 4,
      'avgScore': 82.0,
      'timeSpentMinutes': 34,
      'completions': [
        {'title': 'Safe Pad Disposal', 'date': 'Mar 26, 2026', 'score': '4/5'},
        {'title': 'Iron-rich Foods', 'date': 'Mar 24, 2026', 'score': '4/5'},
      ],
    };
  }

  List<Map<String, String>> _asCompletions(dynamic value) {
    final defaults = List<Map<String, String>>.from(_defaultProgress()['completions'] as List);
    if (value is! List) return defaults;
    final parsed = value.whereType<Map>().map((item) {
      return {
        'title': item['title']?.toString() ?? '',
        'date': item['date']?.toString() ?? '',
        'score': item['score']?.toString() ?? '',
      };
    }).where((item) => item['title']!.isNotEmpty || item['date']!.isNotEmpty || item['score']!.isNotEmpty).toList();
    if (parsed.isEmpty) return defaults;
    if (parsed.length == 1) parsed.add(defaults[1]);
    return parsed.take(2).toList();
  }

  Map<String, dynamic> _progressFrom(dynamic raw) {
    final defaults = _defaultProgress();
    if (raw is! Map) return defaults;
    final data = <String, dynamic>{};
    raw.forEach((key, value) => data[key.toString()] = value);
    return {
      'month': (data['month']?.toString().trim().isNotEmpty ?? false) ? data['month'].toString() : defaults['month'],
      'streakDays': _asInt(data['streakDays'], defaults['streakDays'] as int),
      'lessonsDone': _asInt(data['lessonsDone'], defaults['lessonsDone'] as int),
      'quizzesPassed': _asInt(data['quizzesPassed'], defaults['quizzesPassed'] as int),
      'avgScore': _asDouble(data['avgScore'], defaults['avgScore'] as double),
      'timeSpentMinutes': _asInt(data['timeSpentMinutes'], defaults['timeSpentMinutes'] as int),
      'completions': _asCompletions(data['completions']),
    };
  }

  Future<void> _openEditDialog(Map<String, dynamic> progress) async {
    final uid = _auth.currentUser?.uid;
    final completions = List<Map<String, String>>.from(progress['completions'] as List);
    final monthCtrl = TextEditingController(text: progress['month'] as String);
    final streakCtrl = TextEditingController(text: (progress['streakDays'] as int).toString());
    final lessonsCtrl = TextEditingController(text: (progress['lessonsDone'] as int).toString());
    final quizCtrl = TextEditingController(text: (progress['quizzesPassed'] as int).toString());
    final scoreCtrl = TextEditingController(text: (progress['avgScore'] as double).round().toString());
    final timeCtrl = TextEditingController(text: (progress['timeSpentMinutes'] as int).toString());
    final c1Title = TextEditingController(text: completions[0]['title']);
    final c1Date = TextEditingController(text: completions[0]['date']);
    final c1Score = TextEditingController(text: completions[0]['score']);
    final c2Title = TextEditingController(text: completions[1]['title']);
    final c2Date = TextEditingController(text: completions[1]['date']);
    final c2Score = TextEditingController(text: completions[1]['score']);

    await showModalBottomSheet(
      context: context,
      isScrollControlled: true,
      backgroundColor: Colors.transparent,
      builder: (sheetContext) {
        var isSaving = false;
        return StatefulBuilder(
          builder: (context, setModalState) {
            return Padding(
              padding: EdgeInsets.only(bottom: MediaQuery.of(context).viewInsets.bottom),
              child: Container(
                decoration: const BoxDecoration(
                  color: kWhite,
                  borderRadius: BorderRadius.vertical(top: Radius.circular(24)),
                ),
                child: SafeArea(
                  top: false,
                  child: SingleChildScrollView(
                    padding: const EdgeInsets.fromLTRB(20, 20, 20, 24),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Row(
                          children: [
                            const Expanded(
                              child: Text(
                                'Edit My Progress',
                                style: TextStyle(fontSize: 18, fontWeight: FontWeight.w900, color: kPlum),
                              ),
                            ),
                            IconButton(
                              icon: const Icon(Icons.close, color: kMuted),
                              onPressed: isSaving ? null : () => Navigator.pop(sheetContext),
                            ),
                          ],
                        ),
                        const SizedBox(height: 8),
                        const Text('Update your month, scores and recent completions.', style: TextStyle(color: kMuted, fontSize: 12)),
                        const SizedBox(height: 18),
                        _editField('Month label', monthCtrl, hint: 'April 2026'),
                        const SizedBox(height: 12),
                        Row(
                          children: [
                            Expanded(child: _editField('Streak Days', streakCtrl, hint: '3', type: TextInputType.number)),
                            const SizedBox(width: 10),
                            Expanded(child: _editField('Lessons Done', lessonsCtrl, hint: '7', type: TextInputType.number)),
                          ],
                        ),
                        const SizedBox(height: 12),
                        Row(
                          children: [
                            Expanded(child: _editField('Quizzes Passed', quizCtrl, hint: '4', type: TextInputType.number)),
                            const SizedBox(width: 10),
                            Expanded(child: _editField('Avg Score (%)', scoreCtrl, hint: '82', type: TextInputType.number)),
                          ],
                        ),
                        const SizedBox(height: 12),
                        _editField('Time Spent (minutes)', timeCtrl, hint: '34', type: TextInputType.number),
                        const SizedBox(height: 18),
                        const Text('Recent Completion 1', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w800, color: kPlum)),
                        const SizedBox(height: 8),
                        _editField('Title', c1Title, hint: 'Safe Pad Disposal'),
                        const SizedBox(height: 8),
                        Row(
                          children: [
                            Expanded(child: _editField('Date', c1Date, hint: 'Mar 26, 2026')),
                            const SizedBox(width: 10),
                            Expanded(child: _editField('Score', c1Score, hint: '4/5')),
                          ],
                        ),
                        const SizedBox(height: 16),
                        const Text('Recent Completion 2', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w800, color: kPlum)),
                        const SizedBox(height: 8),
                        _editField('Title', c2Title, hint: 'Iron-rich Foods'),
                        const SizedBox(height: 8),
                        Row(
                          children: [
                            Expanded(child: _editField('Date', c2Date, hint: 'Mar 24, 2026')),
                            const SizedBox(width: 10),
                            Expanded(child: _editField('Score', c2Score, hint: '4/5')),
                          ],
                        ),
                        const SizedBox(height: 20),
                        SizedBox(
                          width: double.infinity,
                          child: ElevatedButton.icon(
                            onPressed: isSaving
                                ? null
                                : () async {
                                    if (uid == null) {
                                      if (!mounted) return;
                                      ScaffoldMessenger.of(this.context).showSnackBar(
                                        const SnackBar(content: Text('Please login first to save progress.')),
                                      );
                                      return;
                                    }
                                    setModalState(() => isSaving = true);
                                    final payload = {
                                      'month': monthCtrl.text.trim().isEmpty ? 'March 2026' : monthCtrl.text.trim(),
                                      'streakDays': _asInt(streakCtrl.text.trim(), 0),
                                      'lessonsDone': _asInt(lessonsCtrl.text.trim(), 0),
                                      'quizzesPassed': _asInt(quizCtrl.text.trim(), 0),
                                      'avgScore': _asDouble(scoreCtrl.text.trim(), 0).clamp(0, 100),
                                      'timeSpentMinutes': _asInt(timeCtrl.text.trim(), 0),
                                      'completions': [
                                        {
                                          'title': c1Title.text.trim().isEmpty ? 'Completion 1' : c1Title.text.trim(),
                                          'date': c1Date.text.trim().isEmpty ? 'Date' : c1Date.text.trim(),
                                          'score': c1Score.text.trim().isEmpty ? '0/5' : c1Score.text.trim(),
                                        },
                                        {
                                          'title': c2Title.text.trim().isEmpty ? 'Completion 2' : c2Title.text.trim(),
                                          'date': c2Date.text.trim().isEmpty ? 'Date' : c2Date.text.trim(),
                                          'score': c2Score.text.trim().isEmpty ? '0/5' : c2Score.text.trim(),
                                        },
                                      ],
                                      'updatedAt': ServerValue.timestamp,
                                    };
                                    try {
                                      await _db.child('users/$uid/progress').update(payload);
                                      if (!mounted) return;
                                      Navigator.pop(sheetContext);
                                      ScaffoldMessenger.of(this.context).showSnackBar(
                                        const SnackBar(content: Text('My Progress updated successfully.')),
                                      );
                                    } catch (_) {
                                      if (!mounted) return;
                                      setModalState(() => isSaving = false);
                                      ScaffoldMessenger.of(this.context).showSnackBar(
                                        const SnackBar(content: Text('Could not save progress. Please try again.')),
                                      );
                                    }
                                  },
                            icon: isSaving
                                ? const SizedBox(
                                    width: 16,
                                    height: 16,
                                    child: CircularProgressIndicator(color: kWhite, strokeWidth: 2),
                                  )
                                : const Icon(Icons.save, size: 18),
                            label: Text(isSaving ? 'Saving...' : 'Save Changes'),
                            style: ElevatedButton.styleFrom(
                              backgroundColor: kRose,
                              foregroundColor: kWhite,
                              padding: const EdgeInsets.symmetric(vertical: 14),
                              shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(12)),
                            ),
                          ),
                        ),
                      ],
                    ),
                  ),
                ),
              ),
            );
          },
        );
      },
    );
  }

  @override
  Widget build(BuildContext context) {
    final uid = _auth.currentUser?.uid;
    return StreamBuilder(
      stream: uid != null ? _db.child('users/$uid/progress').onValue : const Stream.empty(),
      builder: (context, snapshot) {
        final progress = _progressFrom(snapshot.data?.snapshot.value);
        final completions = List<Map<String, String>>.from(progress['completions'] as List);
        return Scaffold(
          backgroundColor: kCream,
          appBar: AppBar(
            backgroundColor: kPlum,
            elevation: 0,
            leading: IconButton(icon: const Icon(Icons.arrow_back, color: kWhite), onPressed: () => Navigator.pop(context)),
            actions: [
              IconButton(
                icon: const Icon(Icons.edit, color: kGold),
                tooltip: 'Edit Progress',
                onPressed: () => _openEditDialog(progress),
              ),
            ],
          ),
          body: ListView(
            padding: const EdgeInsets.only(bottom: 40),
            children: [
              Container(
                padding: const EdgeInsets.fromLTRB(24, 10, 24, 30),
                decoration: const BoxDecoration(color: kPlum, borderRadius: BorderRadius.only(bottomLeft: Radius.circular(32), bottomRight: Radius.circular(32))),
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  const Text('My Progress · ???? ????', style: TextStyle(color: kWhite, fontSize: 22, fontWeight: FontWeight.w900)),
                  const SizedBox(height: 4),
                  Text(progress['month'] as String, style: const TextStyle(color: Color(0x99FFFFFF), fontSize: 13)),
                  const SizedBox(height: 10),
                  const Text('Tap edit icon to update values', style: TextStyle(color: Color(0x99FFFFFF), fontSize: 11)),
                  const SizedBox(height: 24),
                  Container(
                    padding: const EdgeInsets.all(20), decoration: BoxDecoration(gradient: const LinearGradient(colors: [kRose, Color(0xFFC8264D)]), borderRadius: BorderRadius.circular(16)),
                    child: Row(children: [
                      const Icon(Icons.local_fire_department, color: kGold, size: 40),
                      const SizedBox(width: 16),
                      Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Text('${progress['streakDays']}', style: const TextStyle(color: kWhite, fontSize: 24, fontWeight: FontWeight.w900, height: 1.1)),
                        const Text('Day Learning Streak\nKeep going daily', style: TextStyle(color: kWhite, fontSize: 13, fontWeight: FontWeight.w700)),
                      ])),
                    ]),
                  ),
                ]),
              ),
              const SizedBox(height: 24),
              Padding(padding: const EdgeInsets.symmetric(horizontal: 24), child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Row(children: [
                  _gridStat(Icons.menu_book, const Color(0xFF2D7A50), '${progress['lessonsDone']}', 'Lessons Done'), const SizedBox(width: 16),
                  _gridStat(Icons.check_box, kPlum, '${progress['quizzesPassed']}', 'Quizzes Passed'),
                ]),
                const SizedBox(height: 16),
                Row(children: [
                  _gridStat(Icons.track_changes, kRose, '${(progress['avgScore'] as double).round()}%', 'Avg Score'), const SizedBox(width: 16),
                  _gridStat(Icons.timer, kGold, '${progress['timeSpentMinutes']}m', 'Time Spent'),
                ]),
                const SizedBox(height: 32),
                const Text('Earned Badges · ????', style: TextStyle(fontSize: 14, fontWeight: FontWeight.w900, color: kPlum)),
                const SizedBox(height: 16),
                Row(mainAxisAlignment: MainAxisAlignment.spaceBetween, children: [
                  _badgeItem(Icons.shield, kRose, 'Champion', true),
                  _badgeItem(Icons.star, kGold, '7-Day\nStreak', true),
                  _badgeItem(Icons.local_fire_department, Colors.orange, 'Cycle\nPro', false),
                  _badgeItem(Icons.spa, const Color(0xFF2D7A50), 'Community', false),
                ]),
                const SizedBox(height: 32),
                const Text('Recent Completions · ????? ????', style: TextStyle(fontSize: 14, fontWeight: FontWeight.w900, color: kPlum)),
                const SizedBox(height: 16),
                _taskItem(completions[0]['title']!, completions[0]['date']!, completions[0]['score']!),
                _taskItem(completions[1]['title']!, completions[1]['date']!, completions[1]['score']!),
              ])),
            ],
          ),
        );
      },
    );
  }

  Widget _editField(String label, TextEditingController ctrl, {String hint = '', TextInputType type = TextInputType.text}) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(label, style: const TextStyle(fontSize: 11, fontWeight: FontWeight.w700, color: kMuted)),
        const SizedBox(height: 6),
        TextField(
          controller: ctrl,
          keyboardType: type,
          decoration: InputDecoration(
            hintText: hint,
            filled: true,
            fillColor: kCream,
            enabledBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: BorderSide(color: kRose.withOpacity(0.2))),
            focusedBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: kRose, width: 1.5)),
            contentPadding: const EdgeInsets.symmetric(horizontal: 12, vertical: 12),
          ),
        ),
      ],
    );
  }

  Widget _gridStat(IconData icon, Color c, String val, String label) => Expanded(child: Container(padding: const EdgeInsets.all(16), decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16), boxShadow: [BoxShadow(color: kPlum.withOpacity(0.04), blurRadius: 10, offset: const Offset(0, 4))]), child: Column(children: [Icon(icon, color: c, size: 28), const SizedBox(height: 12), Text(val, style: const TextStyle(fontSize: 22, fontWeight: FontWeight.w900, color: kInk)), Text(label, style: const TextStyle(fontSize: 10, color: kMuted))])));
  Widget _badgeItem(IconData icon, Color c, String label, bool earned) => Column(children: [Container(width: 60, height: 60, decoration: BoxDecoration(color: earned ? kWhite : const Color(0xFFE8D9E0), borderRadius: BorderRadius.circular(16), border: Border.all(color: earned ? c.withOpacity(0.3) : Colors.transparent)), child: Icon(icon, color: earned ? c : kMuted.withOpacity(0.3), size: 30)), const SizedBox(height: 8), Text(label, style: TextStyle(fontSize: 10, fontWeight: FontWeight.w700, color: earned ? kInk : kMuted), textAlign: TextAlign.center)]);
  Widget _taskItem(String t, String sub, String score) => Container(margin: const EdgeInsets.only(bottom: 12), padding: const EdgeInsets.all(16), decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16)), child: Row(children: [const Icon(Icons.check_circle, color: kSage, size: 20), const SizedBox(width: 16), Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [Text(t, style: const TextStyle(fontWeight: FontWeight.w800, color: kInk)), Text(sub, style: const TextStyle(fontSize: 11, color: kMuted))])), Container(padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4), decoration: BoxDecoration(color: kRosePale, borderRadius: BorderRadius.circular(8)), child: Text(score, style: const TextStyle(color: kRose, fontSize: 10, fontWeight: FontWeight.w900))) ]));
}

class HelpSupportScreen extends StatelessWidget {
  const HelpSupportScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      appBar: AppBar(
        backgroundColor: kWhite,
        elevation: 0,
        leading: IconButton(icon: const Icon(Icons.arrow_back, color: kInk), onPressed: () => Navigator.pop(context)),
        title: const Text('Help Center · ???', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: kInk)),
      ),
      body: ListView(
        padding: const EdgeInsets.all(24),
        children: [
          Container(
            padding: const EdgeInsets.all(20),
            decoration: BoxDecoration(
              color: const Color(0xFF1E2640),
              borderRadius: BorderRadius.circular(16),
            ),
            child: const Row(
              children: [
                Icon(Icons.support_agent, color: kGold, size: 36),
                SizedBox(width: 12),
                Expanded(
                  child: Text(
                    'Need help? We are here for guidance, safety and support.',
                    style: TextStyle(color: kWhite, fontSize: 13, fontWeight: FontWeight.w700),
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: 24),
          _faq('How do I update profile details?', 'Go to Me > profile photo/edit icon and save your updated details.'),
          _faq('How to use My Progress edit?', 'Open My Progress and tap the edit icon on top-right to update metrics.'),
          _faq('What to do in emergency?', 'Use SOS from Home screen and contact your nearest NGO/clinic helpline immediately.'),
          const SizedBox(height: 24),
          _actionCard(
            icon: Icons.phone_in_talk,
            title: 'Contact NGO',
            subtitle: 'NRSP and local partner contacts',
            onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const ContactNgoScreen())),
          ),
          _actionCard(
            icon: Icons.info_outline,
            title: 'About MSS',
            subtitle: 'Mission, vision and app details',
            onTap: () => Navigator.push(context, MaterialPageRoute(builder: (_) => const AboutMssScreen())),
          ),
        ],
      ),
    );
  }

  Widget _faq(String q, String a) {
    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(14)),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(q, style: const TextStyle(fontSize: 13, fontWeight: FontWeight.w800, color: kPlum)),
          const SizedBox(height: 6),
          Text(a, style: const TextStyle(fontSize: 12, color: kMuted, height: 1.4)),
        ],
      ),
    );
  }

  Widget _actionCard({required IconData icon, required String title, required String subtitle, required VoidCallback onTap}) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        margin: const EdgeInsets.only(bottom: 12),
        padding: const EdgeInsets.all(16),
        decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(14)),
        child: Row(
          children: [
            Container(
              width: 42,
              height: 42,
              decoration: const BoxDecoration(color: kCream, shape: BoxShape.circle),
              child: Icon(icon, color: kPlumMid),
            ),
            const SizedBox(width: 12),
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(title, style: const TextStyle(fontWeight: FontWeight.w800, color: kInk)),
                  Text(subtitle, style: const TextStyle(fontSize: 11, color: kMuted)),
                ],
              ),
            ),
            const Icon(Icons.arrow_forward_ios, size: 14, color: kMuted),
          ],
        ),
      ),
    );
  }
}

class ContactNgoScreen extends StatelessWidget {
  const ContactNgoScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      appBar: AppBar(
        backgroundColor: kWhite,
        elevation: 0,
        leading: IconButton(icon: const Icon(Icons.arrow_back, color: kInk), onPressed: () => Navigator.pop(context)),
        title: const Text('Contact NGO · ?????', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: kInk)),
      ),
      body: ListView(
        padding: const EdgeInsets.all(24),
        children: [
          _contactCard(context, name: 'NRSP Helpline', phone: '+92 42 111 111 777', note: 'Primary support line'),
          _contactCard(context, name: 'Women Support Desk', phone: '+92 300 000 0000', note: 'Local guidance and referral'),
          _contactCard(context, name: 'Emergency Contact', phone: '15', note: 'Immediate emergency response'),
          const SizedBox(height: 16),
          Container(
            padding: const EdgeInsets.all(16),
            decoration: BoxDecoration(
              color: kRosePale.withOpacity(0.7),
              borderRadius: BorderRadius.circular(14),
              border: Border.all(color: kRose.withOpacity(0.4)),
            ),
            child: const Text(
              'Tip: If you are in immediate danger, first use SOS from Home screen and then call emergency contact.',
              style: TextStyle(fontSize: 12, color: kPlum, fontWeight: FontWeight.w700, height: 1.4),
            ),
          ),
        ],
      ),
    );
  }

  Widget _contactCard(BuildContext context, {required String name, required String phone, required String note}) {
    return Container(
      margin: const EdgeInsets.only(bottom: 12),
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(14)),
      child: Row(
        children: [
          Container(
            width: 42,
            height: 42,
            decoration: const BoxDecoration(color: kCream, shape: BoxShape.circle),
            child: const Icon(Icons.call, color: kSage),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(name, style: const TextStyle(fontWeight: FontWeight.w800, color: kInk)),
                Text(phone, style: const TextStyle(fontSize: 13, fontWeight: FontWeight.w700, color: kPlum)),
                Text(note, style: const TextStyle(fontSize: 11, color: kMuted)),
              ],
            ),
          ),
          TextButton(
            onPressed: () => ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text('Dial this number: $phone'))),
            child: const Text('Call'),
          ),
        ],
      ),
    );
  }
}

class AboutMssScreen extends StatelessWidget {
  const AboutMssScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      appBar: AppBar(
        backgroundColor: kWhite,
        elevation: 0,
        leading: IconButton(icon: const Icon(Icons.arrow_back, color: kInk), onPressed: () => Navigator.pop(context)),
        title: const Text('About MSS', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: kInk)),
      ),
      body: ListView(
        padding: const EdgeInsets.all(24),
        children: [
          Container(
            padding: const EdgeInsets.all(20),
            decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16)),
            child: const Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text('Women Support System (MSS)', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w900, color: kPlum)),
                SizedBox(height: 10),
                Text(
                  'MSS helps women with cycle awareness, SOS safety support, learning modules and local NGO connection.',
                  style: TextStyle(fontSize: 12, color: kMuted, height: 1.5),
                ),
              ],
            ),
          ),
          const SizedBox(height: 16),
          _feature(Icons.shield, 'Safety first design'),
          _feature(Icons.school, 'Learning in simple language'),
          _feature(Icons.bar_chart, 'Progress tracking'),
          _feature(Icons.support_agent, 'NGO & helpline support'),
          const SizedBox(height: 20),
          const Center(child: Text('Version 1.0.0', style: TextStyle(fontSize: 12, color: kMuted))),
        ],
      ),
    );
  }

  Widget _feature(IconData icon, String text) {
    return Container(
      margin: const EdgeInsets.only(bottom: 10),
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(12)),
      child: Row(
        children: [
          Icon(icon, color: kPlumMid, size: 20),
          const SizedBox(width: 10),
          Text(text, style: const TextStyle(fontWeight: FontWeight.w700, color: kInk)),
        ],
      ),
    );
  }
}

class PrivacyScreen extends StatelessWidget {
  const PrivacyScreen({super.key});
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      appBar: AppBar(backgroundColor: kWhite, elevation: 0, leading: IconButton(icon: const Icon(Icons.arrow_back, color: kInk), onPressed: () => Navigator.pop(context)), title: const Text('Privacy ï¿½ ?????????', style: TextStyle(fontSize: 15, fontWeight: FontWeight.w800, color: kInk))),
      body: ListView(
        padding: const EdgeInsets.all(24),
        children: [
          Container(
            padding: const EdgeInsets.all(20), decoration: BoxDecoration(color: const Color(0xFF1E2640), borderRadius: BorderRadius.circular(16)),
            child: Row(children: [
              const Icon(Icons.lock, color: kGold, size: 40),
              const SizedBox(width: 16),
              const Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text('Your data is safe', style: TextStyle(color: kWhite, fontSize: 16, fontWeight: FontWeight.w900)),
                SizedBox(height: 6),
                Text('Ø¢Ø¬ Ú©ÛŒØ³Ø§ Ù…Ø­Ø³ÙˆØ³ Ú©Ø±Ø±ÛÛŒ ÛÛŒÚº?', style: TextStyle(color: Color(0x99FFFFFF), fontSize: 11, height: 1.5)),
              ])),
            ]),
          ),
          const SizedBox(height: 32),
          const Text('DATA CONTROLS Â· ÚˆÛŒÙ¹Ø§ Ú©Ù†Ù¹Ø±ÙˆÙ„Ø²', style: TextStyle(fontSize: 10, fontWeight: FontWeight.w800, color: kMuted, letterSpacing: 1)),
          const SizedBox(height: 16),
          _toggleRow(Icons.location_on, 'Location Access Â· Ù…Ù‚Ø§Ù… ØªÚ© Ø±Ø³Ø§Ø¦ÛŒ', 'Used only for map & SOS alerts', true),
          _toggleRow(Icons.bar_chart, 'Anonymous Usage Data', 'Help improve MSS for all users', true),
          _toggleRow(Icons.group, 'Share with NGO Â· Ø§ÛŒÙ† Ø¬ÛŒ Ø§Ùˆ Ú©Û’ Ø³Ø§ØªÚ¾ Ø´ÛŒØ¦Ø± Ú©Ø±ÛŒÚº', 'Allow NRSP to see anonymized data', false),
          const SizedBox(height: 32),
          const Text('LEGAL Â· Ù‚Ø§Ù†ÙˆÙ†ÛŒ', style: TextStyle(fontSize: 10, fontWeight: FontWeight.w800, color: kMuted, letterSpacing: 1)),
          const SizedBox(height: 16),
          _linkRow(Icons.description, 'Privacy Policy Â· Ø±Ø§Ø²Ø¯Ø§Ø±ÛŒ Ú©ÛŒ Ù¾Ø§Ù„ÛŒØ³ÛŒ', 'Read our full policy'),
          _linkRow(Icons.gavel, 'Terms of Use Â· Ø´Ø±Ø§Ø¦Ø· Ùˆ Ø¶ÙˆØ§Ø¨Ø·', 'App usage conditions'),
          const SizedBox(height: 32),
          const Text('Danger Zone Â· Ø®Ø·Ø±Ù†Ø§Ú© Ø²ÙˆÙ†', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w900, color: kRose)),
          const SizedBox(height: 16),
          Container(
            padding: const EdgeInsets.all(16), decoration: BoxDecoration(color: kRosePale.withOpacity(0.5), borderRadius: BorderRadius.circular(16), border: Border.all(color: kRose.withOpacity(0.5), width: 2)),
            child: Column(children: [
              const Row(mainAxisAlignment: MainAxisAlignment.center, children: [Icon(Icons.delete_forever, color: kRose, size: 18), SizedBox(width: 8), Text('Delete My Data Â· Ù…ÛŒØ±Ø§ ÚˆÛŒÙ¹Ø§ Ø­Ø°Ù Ú©Ø±ÛŒÚº', style: TextStyle(color: kRose, fontWeight: FontWeight.w800, fontSize: 13))]),
              const SizedBox(height: 16),
              const Divider(color: kRosePale, thickness: 1, height: 1),
              const SizedBox(height: 16),
              Row(mainAxisAlignment: MainAxisAlignment.center, children: [Icon(Icons.logout, color: kRose.withOpacity(0.7), size: 18), const SizedBox(width: 8), Text('Logout from all devices', style: TextStyle(color: kRose.withOpacity(0.7), fontWeight: FontWeight.w700, fontSize: 13))]),
            ]),
          ),
        ],
      ),
    );
  }
  Widget _toggleRow(IconData icon, String title, String sub, bool val) => Container(margin: const EdgeInsets.only(bottom: 12), padding: const EdgeInsets.all(16), decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16)), child: Row(children: [Container(padding: const EdgeInsets.all(8), decoration: BoxDecoration(color: kCream, borderRadius: BorderRadius.circular(8)), child: Icon(icon, color: kPlumMid, size: 20)), const SizedBox(width: 16), Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [Text(title, style: const TextStyle(fontWeight: FontWeight.w800, color: kInk)), Text(sub, style: const TextStyle(fontSize: 11, color: kMuted))])), Switch(value: val, onChanged: (v){}, activeColor: kWhite, activeTrackColor: kSage)]));
  Widget _linkRow(IconData icon, String title, String sub) => Container(margin: const EdgeInsets.only(bottom: 12), padding: const EdgeInsets.all(16), decoration: BoxDecoration(color: kWhite, borderRadius: BorderRadius.circular(16)), child: Row(children: [Icon(icon, color: kMuted, size: 20), const SizedBox(width: 16), Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [Text(title, style: const TextStyle(fontWeight: FontWeight.w800, color: kInk)), Text(sub, style: const TextStyle(fontSize: 11, color: kMuted))])), const Icon(Icons.arrow_forward_ios, color: kMuted, size: 14)]));
}

// -------------------------------------------------------
// BOTTOM NAV
// -------------------------------------------------------
class _BottomNav extends StatelessWidget {
  final int activeIndex;
  const _BottomNav({required this.activeIndex});

  @override
  Widget build(BuildContext context) {
    final items = [
      {'icon': Icons.home_rounded, 'label': 'Home'},
      {'icon': Icons.location_on_outlined, 'label': 'Map'},
      {'icon': Icons.smart_toy_outlined, 'label': 'AI'},
      {'icon': Icons.menu_book_outlined, 'label': 'Learn'},
      {'icon': Icons.person_outline, 'label': 'Me'},
    ];
    return Container(
      decoration: BoxDecoration(color: kWhite, border: Border(top: BorderSide(color: kPlum.withOpacity(0.1), width: 0.5))),
      padding: const EdgeInsets.symmetric(vertical: 10),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceAround,
        children: List.generate(items.length, (i) {
          bool sel = i == activeIndex;
          return GestureDetector(
            onTap: () {
              if (i == 0 && activeIndex != 0) Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const HomeScreen()));
              if (i == 1 && activeIndex != 1) Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const MapScreen()));
              if (i == 2 && activeIndex != 2) Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const AiChatScreen()));
              if (i == 3 && activeIndex != 3) Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const LearnScreen()));
              if (i == 4 && activeIndex != 4) Navigator.pushReplacement(context, MaterialPageRoute(builder: (_) => const MeScreen()));
            },
            child: Column(mainAxisSize: MainAxisSize.min, children: [
              Icon(items[i]['icon'] as IconData, color: sel ? kRose : kMuted, size: 22),
              const SizedBox(height: 2),
              Text(items[i]['label'] as String, style: TextStyle(fontSize: 9, color: sel ? kRose : kMuted, fontWeight: sel ? FontWeight.w700 : FontWeight.normal)),
              if (sel) Container(width: 4, height: 4, margin: const EdgeInsets.only(top: 2), decoration: const BoxDecoration(color: kRose, shape: BoxShape.circle)),
            ]),
          );
        }),
      ),
    );
  }
}

// -------------------------------------------------------
// FIELD WORKER
// -------------------------------------------------------
class FieldWorkerScreen extends StatefulWidget {
  const FieldWorkerScreen({super.key});
  @override
  State<FieldWorkerScreen> createState() => _FieldWorkerScreenState();
}

class _FieldWorkerScreenState extends State<FieldWorkerScreen> {
  final _nameCtrl = TextEditingController();
  final _villageCtrl = TextEditingController();
  String _purpose = 'Kit Delivery';
  String _health = 'Mild';
  bool _isSaving = false;

  void _saveRecord() async {
    if (_nameCtrl.text.isEmpty || _villageCtrl.text.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Please fill all fields', style: TextStyle(color: kWhite)), backgroundColor: kRose));
      return;
    }
    setState(() => _isSaving = true);
    await FirebaseDatabase.instance.ref().child('field_records').push().set({
      'beneficiary': _nameCtrl.text,
      'village': _villageCtrl.text,
      'purpose': _purpose,
      'health': _health,
      'timestamp': ServerValue.timestamp,
      'status': 'offline_sync',
    });
    setState(() {
      _nameCtrl.clear();
      _villageCtrl.clear();
      _purpose = 'Kit Delivery';
      _health = 'None';
      _isSaving = false;
    });
    if (mounted) {
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Record Saved! Â· Ø±ÛŒÚ©Ø§Ø±Úˆ Ù…Ø­ÙÙˆØ¸ ÛÙˆ Ú¯ÛŒØ§!', style: TextStyle(color: kWhite)), backgroundColor: kSage));
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: kCream,
      appBar: AppBar(
        backgroundColor: const Color(0xFF2D7A50),
        elevation: 0,
        leading: IconButton(icon: const Icon(Icons.arrow_back, color: kWhite), onPressed: () => Navigator.pop(context)),
        actions: [
          Container(
            margin: const EdgeInsets.only(right: 16, top: 12, bottom: 12),
            padding: const EdgeInsets.symmetric(horizontal: 12),
            decoration: BoxDecoration(color: kWhite.withOpacity(0.15), borderRadius: BorderRadius.circular(20), border: Border.all(color: kGold.withOpacity(0.5))),
            child: const Row(children: [Icon(Icons.wifi_off, color: kGold, size: 12), SizedBox(width: 6), Text('OFFLINE MODE', style: TextStyle(color: kGold, fontSize: 10, fontWeight: FontWeight.w800))]),
          )
        ],
      ),
      body: Column(
        children: [
          Container(
            width: double.infinity, padding: const EdgeInsets.fromLTRB(20, 10, 20, 30), color: const Color(0xFF2D7A50),
            child: const Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text('Field Worker Panel', style: TextStyle(color: kWhite, fontSize: 22, fontWeight: FontWeight.w900)),
              Text('nusrat ï¿½ NGO: NRSP', style: TextStyle(color: Color(0x99FFFFFF), fontSize: 12)),
            ]),
          ),
          Expanded(
            child: ListView(
              padding: const EdgeInsets.all(20),
              children: [
                Container(
                  padding: const EdgeInsets.all(16), decoration: BoxDecoration(color: kGold.withOpacity(0.1), borderRadius: BorderRadius.circular(12), border: Border.all(color: kGold.withOpacity(0.3))),
                  child: Row(children: [
                    const Icon(Icons.flash_on, color: kGold, size: 20),
                    const SizedBox(width: 12),
                    const Expanded(child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                      Text('3 records pending sync', style: TextStyle(color: Color(0xFFB57C00), fontSize: 13, fontWeight: FontWeight.w900)),
                      Text('Will upload when online', style: TextStyle(color: Color(0xFFB57C00), fontSize: 11)),
                    ])),
                    Icon(Icons.sync, color: kGold.withOpacity(0.5), size: 20),
                  ]),
                ),
                const SizedBox(height: 24),
                _label('BENEFICIARY NAME Â· ÙØ§Ø¦Ø¯Û Ø§Ù¹Ú¾Ø§Ù†Û’ ÙˆØ§Ù„Û’ Ú©Ø§ Ù†Ø§Ù…'),
                _inputField(_nameCtrl, Icons.person_outline, 'Rashida Begum'),
                const SizedBox(height: 16),
                _label('VILLAGE / AREA ï¿½ ????'),
                _inputField(_villageCtrl, Icons.location_on_outlined, 'Chak 45 GB'),
                const SizedBox(height: 24),
                _label('VISIT PURPOSE Â· Ø¯ÙˆØ±Û’ Ú©Ø§ Ù…Ù‚ØµØ¯'),
                Wrap(spacing: 8, runSpacing: 8, children: [
                  _chip('Kit Delivery', _purpose, (v) => setState(() => _purpose = v)),
                  _chip('Awareness', _purpose, (v) => setState(() => _purpose = v)),
                  _chip('Follow-up', _purpose, (v) => setState(() => _purpose = v)),
                ]),
                const SizedBox(height: 24),
                _label('HEALTH CONCERN Â· ØµØ­Øª Ú©Ø§ Ù…Ø³Ø¦Ù„Û'),
                Wrap(spacing: 8, runSpacing: 8, children: [
                  _chip('None', _health, (v) => setState(() => _health = v)),
                  _chip('Mild', _health, (v) => setState(() => _health = v), color: kGold),
                  _chip('Urgent', _health, (v) => setState(() => _health = v), color: kRose),
                ]),
              ],
            ),
          ),
          SafeArea(
            child: GestureDetector(
              onTap: _isSaving ? null : _saveRecord,
              child: Container(
                margin: const EdgeInsets.all(20),
                padding: const EdgeInsets.symmetric(vertical: 16),
                decoration: BoxDecoration(color: const Color(0xFF2D7A50), borderRadius: BorderRadius.circular(12)),
                child: Row(mainAxisAlignment: MainAxisAlignment.center, children: [
                  if (_isSaving) const SizedBox(width: 20, height: 20, child: CircularProgressIndicator(color: kWhite, strokeWidth: 2)) else const Icon(Icons.save, color: kWhite, size: 20),
                  const SizedBox(width: 10),
                  const Text('Save Record ï¿½ ????? ????', style: TextStyle(color: kWhite, fontSize: 16, fontWeight: FontWeight.w800)),
                ]),
              ),
            ),
          )
        ],
      ),
    );
  }

  Widget _label(String txt) => Padding(padding: const EdgeInsets.only(bottom: 8), child: Text(txt, style: const TextStyle(fontSize: 10, fontWeight: FontWeight.w900, color: kPlum, letterSpacing: 0.5)));
  Widget _inputField(TextEditingController ctrl, IconData icon, String hint) => TextField(controller: ctrl, style: const TextStyle(fontWeight: FontWeight.w700, color: kInk), decoration: InputDecoration(hintText: hint, hintStyle: const TextStyle(color: Color(0x66000000)), prefixIcon: Icon(icon, color: kSage), filled: true, fillColor: kWhite, enabledBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: Color(0xFFE8D9E0), width: 1.5)), focusedBorder: OutlineInputBorder(borderRadius: BorderRadius.circular(12), borderSide: const BorderSide(color: kSage, width: 2)), contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 16)));
  Widget _chip(String label, String groupVal, Function(String) onSel, {Color? color}) {
    bool sel = label == groupVal;
    Color c = color ?? kRose;
    return GestureDetector(
      onTap: () => onSel(label),
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 10),
        decoration: BoxDecoration(color: sel ? c.withOpacity(0.1) : kWhite, borderRadius: BorderRadius.circular(20), border: Border.all(color: sel ? c : const Color(0xFFE8D9E0), width: 1.5)),
        child: Text(label, style: TextStyle(color: sel ? c : kMuted, fontSize: 12, fontWeight: FontWeight.w800)),
      ),
    );
  }
}


// -------------------------------------------------------
// CYCLE TRACKER SCREEN
// -------------------------------------------------------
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
        title: const Text('Cycle Settings ? ???? ???', style: TextStyle(color: kPlum, fontWeight: FontWeight.w900)),
        backgroundColor: kWhite, elevation: 0,
        leading: IconButton(icon: const Icon(Icons.arrow_back, color: kInk), onPressed: () => Navigator.pop(context)),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(24),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          const Text('Last Period Started On:', style: TextStyle(fontSize: 16, fontWeight: FontWeight.w800, color: kPlum)),
          const Text('Ø¢Ø¬ Ú©ÛŒØ³Ø§ Ù…Ø­Ø³ÙˆØ³ Ú©Ø±Ø±ÛÛŒ ÛÛŒÚº?', style: TextStyle(fontSize: 14, color: kPlumMid)),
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
          const Text('Ø¢Ø¬ Ú©ÛŒØ³Ø§ Ù…Ø­Ø³ÙˆØ³ Ú©Ø±Ø±ÛÛŒ ÛÛŒÚº?', style: TextStyle(fontSize: 14, color: kPlumMid)),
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
              child: const Text('Save Settings Â· Ù…Ø­ÙÙˆØ¸ Ú©Ø±ÛŒÚº', textAlign: TextAlign.center, style: TextStyle(color: kWhite, fontSize: 16, fontWeight: FontWeight.w800)),
            ),
          ),
        ]),
      )
    );
  }
}









