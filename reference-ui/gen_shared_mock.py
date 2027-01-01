import json, pathlib, re, shutil

root = pathlib.Path(__file__).resolve().parent
fake = json.loads((root / 'fake-data.json').read_text())
aimeee_pub = pathlib.Path('/Users/blee/src/aimeee/apps/prototype/public')
fixtures = (aimeee_pub.parent / 'src/app/proto/_fixtures/index.ts').read_text()
s = fixtures.index('export const HOME_MODULES')
e = fixtures.index('];', s)
icon_srcs = re.findall(r"label:\s*'([^']+)'[\s\S]*?src:\s*withBasePath\('([^']+)'\)", fixtures[s:e])
for label, src in icon_srcs:
    clean = pathlib.Path(src).stem.replace('-', '_')
    src_p = aimeee_pub / src.lstrip('/')
    assert src_p.exists(), src_p
    for dest in [root/'html/assets', root/'android/app/src/main/res/drawable-nodpi', root/'ios/Resources']:
        shutil.copy2(src_p, dest / f'{clean}.png')

# 1. JS data
(root / 'html/data.js').write_text('// Generated from ../fake-data.json — local fake data only (no server).\nwindow.FAKE_DATA = ' + json.dumps(fake, ensure_ascii=False, indent=2) + ';\n')

# 2. Typed Kotlin & Swift structs from schema
def simple_type(v, lang):
    if isinstance(v, bool): return 'Boolean' if lang=='kt' else 'Bool'
    if isinstance(v, int): return 'Int'
    if isinstance(v, str): return 'String'
    if v is None: return 'String?' if lang=='kt' else 'String?'
    raise ValueError(v)

def lit(v, lang):
    if isinstance(v, str):
        s = json.dumps(v, ensure_ascii=False)
        if lang == 'kt':
            s = s.replace('$', '\\$')
        return s
    if isinstance(v, bool): return 'true' if v else 'false'
    if isinstance(v, (int, float)): return str(v)
    if v is None: return 'null' if lang == 'kt' else 'nil'
    raise ValueError(v)

kt_classes = []
kt_inits = []
sw_structs = []
sw_statics = []

def pascal(name):
    return ''.join(w.capitalize() for w in re.split(r'[_\s]', name)) + 'Item'

def add_flat_struct(kname, cname, items_list):
    keys = list(items_list[0].keys())
    for it in items_list:
        assert list(it.keys()) == keys, f'key mismatch {kname}'
    # kt data class
    props = [f'    val {kk}: {simple_type(items_list[0][kk], "kt")}' + (' = null' if items_list[0][kk] is None else '') for kk in keys]
    kt_classes.append(f'data class {cname}(\n' + ',\n'.join(props) + '\n)\n')
    # swift struct
    sprops = [f'    var {kk}: {simple_type(items_list[0][kk], "swift")}' + (' = nil' if items_list[0][kk] is None else '') for kk in keys]
    sw_structs.append(f'struct {cname} {{\n' + '\n'.join(sprops) + '\n}\n')

# Flat top-level dicts and arrays of flat dicts
for k, v in fake.items():
    if k == 'taskPack':
        continue
    if k == 'meta':
        cname = 'MetaInfo'
        add_flat_struct(k, cname, [v])
        kt_inits.append(f'    val meta = {cname}(' + ', '.join(f'{kk} = {lit(v[kk], "kt")}' for kk in v.keys()) + ')')
        sw_statics.append(f'    static let meta = {cname}(' + ', '.join(f'{kk}: {lit(v[kk], "swift")}' for kk in v.keys()) + ')')
    elif isinstance(v, dict) and all(not isinstance(x, (dict, list)) for x in v.values()):
        cname = pascal(k)
        add_flat_struct(k, cname, [v])
        kt_inits.append(f'    val {k} = {cname}(' + ', '.join(f'{kk} = {lit(v[kk], "kt")}' for kk in v.keys()) + ')')
        sw_statics.append(f'    static let {k} = {cname}(' + ', '.join(f'{kk}: {lit(v[kk], "swift")}' for kk in v.keys()) + ')')
    elif isinstance(v, list) and v and isinstance(v[0], dict) and all(not isinstance(x, (dict, list)) for x in v[0].values()):
        cname = pascal(k)
        add_flat_struct(k, cname, v)
        rows_kt = [f'        {cname}(' + ', '.join(f'{kk} = {lit(it[kk], "kt")}' for kk in it.keys()) + ')' for it in v]
        kt_inits.append(f'    val {k}: List<{cname}> = listOf(\n' + ',\n'.join(rows_kt) + '\n    )')
        rows_sw = [f'        {cname}(' + ', '.join(f'{kk}: {lit(it[kk], "swift")}' for kk in it.keys()) + ')' for it in v]
        sw_statics.append(f'    static let {k}: [{cname}] = [\n' + ',\n'.join(rows_sw) + '\n    ]')

# taskPack nested custom structs
kt_classes.append('''data class TaskStepItem(
    val heading: String,
    val body: String
)
''')
sw_structs.append('''struct TaskStepItem {
    var heading: String
    var body: String
}
''')
kt_classes.append('''data class TaskDayItem(
    val day: Int,
    val title: String,
    val durationLabel: String,
    val script: String,
    val needLabel: String,
    val steps: List<TaskStepItem>,
    val reactions: List<String>,
    val responses: List<String>,
    val refusal: String? = null
)
''')
sw_structs.append('''struct TaskDayItem {
    var day: Int
    var title: String
    var durationLabel: String
    var script: String
    var needLabel: String
    var steps: [TaskStepItem]
    var reactions: [String]
    var responses: [String]
    var refusal: String? = nil
}
''')
kt_classes.append('''data class TaskPackItem(
    val id: String,
    val title: String,
    val ageLabel: String,
    val outcomesHeading: String? = null,
    val totalDays: Int,
    val days: List<TaskDayItem>
)
''')
sw_structs.append('''struct TaskPackItem {
    var id: String
    var title: String
    var ageLabel: String
    var outcomesHeading: String? = nil
    var totalDays: Int
    var days: [TaskDayItem]
}
''')

tp = fake['taskPack']
day_exprs_kt = []
day_exprs_sw = []
for d in tp['days']:
    steps_kt = 'listOf(' + ', '.join(f'TaskStepItem(heading = {lit(st["heading"], "kt")}, body = {lit(st["body"], "kt")})' for st in d['steps']) + ')'
    steps_sw = '[' + ', '.join(f'TaskStepItem(heading: {lit(st["heading"], "swift")}, body: {lit(st["body"], "swift")})' for st in d['steps']) + ']'
    r_kt = 'listOf(' + ', '.join(lit(r, 'kt') for r in d['reactions']) + ')'
    r_sw = '[' + ', '.join(lit(r, 'swift') for r in d['reactions']) + ']'
    resp_kt = 'listOf(' + ', '.join(lit(r, 'kt') for r in d['responses']) + ')'
    resp_sw = '[' + ', '.join(lit(r, 'swift') for r in d['responses']) + ']'
    ref_kt = lit(d['refusal'], 'kt') if d['refusal'] is not None else 'null'
    ref_sw = lit(d['refusal'], 'swift') if d['refusal'] is not None else 'nil'
    day_exprs_kt.append(f'''        TaskDayItem(day = {d["day"]}, title = {lit(d["title"], "kt")}, durationLabel = {lit(d["durationLabel"], "kt")}, script = {lit(d["script"], "kt")}, needLabel = {lit(d["needLabel"], "kt")}, steps = {steps_kt}, reactions = {r_kt}, responses = {resp_kt}, refusal = {ref_kt})''')
    day_exprs_sw.append(f'''        TaskDayItem(day: {d["day"]}, title: {lit(d["title"], "swift")}, durationLabel: {lit(d["durationLabel"], "swift")}, script: {lit(d["script"], "swift")}, needLabel: {lit(d["needLabel"], "swift")}, steps: {steps_sw}, reactions: {r_sw}, responses: {resp_sw}, refusal: {ref_sw})''')

kt_inits.append(f'''    val taskPack = TaskPackItem(
        id = {lit(tp["id"], "kt")}, title = {lit(tp["title"], "kt")}, ageLabel = {lit(tp["ageLabel"], "kt")},
        outcomesHeading = null, totalDays = {tp["totalDays"]},
        days = listOf(
''' + ',\n'.join(day_exprs_kt) + '\n        )\n    )')
sw_statics.append(f'''    static let taskPack = TaskPackItem(
        id: {lit(tp["id"], "swift")}, title: {lit(tp["title"], "swift")}, ageLabel: {lit(tp["ageLabel"], "swift")},
        outcomesHeading: nil, totalDays: {tp["totalDays"]},
        days: [
''' + ',\n'.join(day_exprs_sw) + '\n        ]\n    )')

kt_all = 'package com.aimeee.refui.data\n\n' + '\n'.join(kt_classes) + '\nobject FakeData {\n' + '\n'.join(kt_inits) + '\n}\n'
(root / 'android/app/src/main/java/com/aimeee/refui/data/FakeData.kt').write_text(kt_all)

sw_all = 'import Foundation\n\n' + '\n'.join(sw_structs) + '\nenum FakeData {\n' + '\n'.join(sw_statics) + '\n}\n'
(root / 'ios/Shared/FakeData.swift').write_text(sw_all)

print('generated data.js, FakeData.kt, FakeData.swift')
# Verify icon files copied
print('icon_org exists in all 3:', [(p / 'icon_org.png').exists() for p in [root/'html/assets', root/'android/app/src/main/res/drawable-nodpi', root/'ios/Resources']])
