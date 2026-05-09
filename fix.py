import re

with open('c:/Users/lenovo/Downloads/HerAid/lib/main.dart', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace block 1
content = re.sub(
    r'} on FirebaseAuthException catch \(e\) \{\s*setState\(\(\) => _error = e\.message \?\? [^;]+;\s*\} finally \{',
    r'} on FirebaseAuthException catch (e) {\n      setState(() => _error = e.message ?? "Error");\n    } catch (e) {\n      setState(() => _error = e.toString());\n    } finally {',
    content
)

with open('c:/Users/lenovo/Downloads/HerAid/lib/main.dart', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done")
