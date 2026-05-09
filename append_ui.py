import os

code_to_append = """
// ═══════════════════════════════════════════════════════
// FIELD WORKER
// ═══════════════════════════════════════════════════════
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
      ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Record Saved! · ریکارڈ محفوظ ہو گیا', style: TextStyle(color: kWhite)), backgroundColor: kSage));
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
              Text('nusrat · NGO: NRSP', style: TextStyle(color: Color(0x99FFFFFF), fontSize: 12)),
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
                _label('BENEFICIARY NAME · مستفید کا نام'),
                _inputField(_nameCtrl, Icons.person_outline, 'Rashida Begum'),
                const SizedBox(height: 16),
                _label('VILLAGE / AREA · گاؤں'),
                _inputField(_villageCtrl, Icons.location_on_outlined, 'Chak 45 GB'),
                const SizedBox(height: 24),
                _label('VISIT PURPOSE · دورے کا مقصد'),
                Wrap(spacing: 8, runSpacing: 8, children: [
                  _chip('Kit Delivery', _purpose, (v) => setState(() => _purpose = v)),
                  _chip('Awareness', _purpose, (v) => setState(() => _purpose = v)),
                  _chip('Follow-up', _purpose, (v) => setState(() => _purpose = v)),
                ]),
                const SizedBox(height: 24),
                _label('HEALTH CONCERN · صحت کا مسئلہ'),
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
                  const Text('Save Record · محفوظ کریں', style: TextStyle(color: kWhite, fontSize: 16, fontWeight: FontWeight.w800)),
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
"""

with open('lib/main.dart', 'a', encoding='utf-8') as f:
    f.write(code_to_append)
print("Successfully appended FieldWorkerScreen to main.dart")
