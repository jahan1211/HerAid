import 'dart:io';
import 'dart:convert';

void main() {
  final file = File('lib/main.dart');
  final String badText = file.readAsStringSync(); // Reads as UTF-8 by default
  
  // Mapping CP1252 back to bytes
  final Map<int, int> cp1252ToByte = {
    0x20AC: 0x80, 0x81: 0x81, 0x201A: 0x82, 0x0192: 0x83,
    0x201E: 0x84, 0x2026: 0x85, 0x2020: 0x86, 0x2021: 0x87,
    0x02C6: 0x88, 0x2030: 0x89, 0x0160: 0x8A, 0x2039: 0x8B,
    0x0152: 0x8C, 0x8D: 0x8D, 0x017D: 0x8E, 0x8F: 0x8F,
    0x90: 0x90, 0x2018: 0x91, 0x2019: 0x92, 0x201C: 0x93,
    0x201D: 0x94, 0x2022: 0x95, 0x2013: 0x96, 0x2014: 0x97,
    0x02DC: 0x98, 0x2122: 0x99, 0x0161: 0x9A, 0x203A: 0x9B,
    0x0153: 0x9C, 0x9D: 0x9D, 0x017E: 0x9E, 0x0178: 0x9F,
  };

  final List<int> rawBytes = [];
  bool modified = false;

  for (int i = 0; i < badText.length; i++) {
    int codeUnit = badText.codeUnitAt(i);
    // Is it a typical bad CP1252 code point that was forced to UTF-8?
    if (codeUnit <= 0x7F) {
      rawBytes.add(codeUnit);
    } else if (codeUnit >= 0xA0 && codeUnit <= 0xFF) {
      rawBytes.add(codeUnit);
      modified = true;
    } else if (cp1252ToByte.containsKey(codeUnit)) {
      rawBytes.add(cp1252ToByte[codeUnit]!);
      modified = true;
    } else {
      // Pass-through anything else, maybe emojis weren't broken.
      // Wait, emojis are > 0xFFFF so they use surrogate pairs when read as UTF-16
      // But if powershell read them as CP1252, they were shattered into 4 bytes in the 0-255 range.
      // E.g., F0 9F ... -> ðŸ...
      // So all codeUnits SHOULD be <= 0xFF (mapped to actual unicode points or 1:1)
      // If codeUnit > 0xFF and not in our CP1252 map, it's either an unchanged char or totally broken.
      rawBytes.add(codeUnit & 0xFF); 
      // Force it back to byte anyway since we assume 100% of the string is shattered CP1252
    }
  }

  if (modified) {
    try {
      String fixedText = utf8.decode(rawBytes, allowMalformed: true);
      file.writeAsStringSync(fixedText);
      print('SUCCESS: Encoding restored');
    } catch (e) {
      print('DECODE ERROR: \$e');
    }
  } else {
    print('NO CHANGES NEEDED');
  }
}
