import 'dart:io';

void main() {
  var file = File('c:/Users/lenovo/Downloads/HerAid/lib/main.dart');
  var content = file.readAsStringSync();
  
  content = content.replaceAll(
    "setState(() => _error = e.message ?? 'Error  ???? ????');",
    "setState(() => _error = e.message ?? 'Error');\\n    } catch (e) {\\n      setState(() => _error = e.toString());"
  );
  
  content = content.replaceAll(
    "setState(() => _error = e.message ?? 'Wrong credentials  ??? ???????');",
    "setState(() => _error = e.message ?? 'Wrong credentials');\\n    } catch (e) {\\n      setState(() => _error = e.toString());"
  );
  
  file.writeAsStringSync(content);
  print('Done');
}
