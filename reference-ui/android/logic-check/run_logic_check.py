#!/usr/bin/env python3
import pathlib
import shutil
import subprocess

root = pathlib.Path(__file__).resolve().parents[1]
gh = pathlib.Path.home() / ".gradle/caches"
jars = [
    list(gh.glob("**/kotlin-compiler-embeddable-2.2.10.jar"))[0],
    list(gh.glob("**/kotlin-stdlib-2.2.10.jar"))[0],
    sorted(gh.glob("**/kotlinx-coroutines-core-jvm-1.9.0.jar"))[-1],
]
ann_jars = sorted((gh / "modules-2/files-2.1/org.jetbrains/annotations").glob("23.0.0/*/annotations-23.0.0.jar"))
ann = ann_jars[0] if ann_jars else sorted(gh.glob("**/annotations-23.0.0.jar"))[-1]
compiler_cp = ":".join(str(j) for j in jars + [ann])
out = pathlib.Path("/tmp/refui-kt-logic-classes")
if out.exists():
    shutil.rmtree(out)
out.mkdir(parents=True)

base = root / "app/src/main/java/com/aimeee/refui"
sources = [
    base / "data/FakeData.kt",
    base / "nav/Router.kt",
    base / "state/PureLogic.kt",
    root / "logic-check/LogicCheckMain.kt",
]
subprocess.run(
    [
        "java", "-cp", compiler_cp,
        "org.jetbrains.kotlin.cli.jvm.K2JVMCompiler",
        "-no-stdlib", "-no-reflect",
        "-classpath", f"{jars[1]}:{ann}",
        "-d", str(out),
    ] + [str(p) for p in sources],
    check=True,
)
subprocess.run(["java", "-cp", f"{out}:{jars[1]}:{ann}", "LogicCheckMainKt"], check=True)
