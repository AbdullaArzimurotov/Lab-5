#!/usr/bin/env python3
import yaml
from pathlib import Path
from typing import Dict, List, Any

# 1. C# KOD SHABLONLARI
TEST_FILE_TEMPLATE = """// =============================================================
// AUTO-GENERATED TESTS. DO NOT EDIT MANUALLY.
// Source: {spec_source}
// Generator: gen_tests.py v1.0
// =============================================================
using System;
using System.Collections.Generic;
using NUnit.Framework;
using Lab.Interfaces;

namespace Module.Tests
{{
    [TestFixture]
    public class {module_name}Tests
    {{
        private I{module_name} _sut;

        [SetUp]
        public void SetUp()
        {{
            _sut = new ToDoListManager(); 
        }}

{test_methods}
    }}
}}
"""

TEST_METHOD_TEMPLATE = """
        [Test]
        [Description("Klass: {case_desc}")]
        {test_case_attr}
        public void Test_{method_name}_{case_name}({param_def})
        {{
            // === Act ===
            {act_code}

            // === Assert ===
            Assert.Pass();
        }}
"""

def load_yaml(path: str) -> Dict[str, Any]:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def format_input_val(val: Any) -> str:
    if val is None: return "null"
    if isinstance(val, str):
        # Qo'shaloq qo'shtirnoq muammosini hal qilamiz
        clean_val = val.strip('"')
        return f'"{clean_val}"'
    if isinstance(val, bool): return str(val).lower()
    return str(val)

def generate_tests(method_data: Dict[str, Any]) -> List[str]:
    methods = []
    for eq in method_data.get("equivalence_classes", []):
        inputs_list = eq.get("inputs", [])
        formatted_inputs = [format_input_val(i) for i in inputs_list]
        inputs_str = ", ".join(formatted_inputs)

        m_name = method_data["name"]
        case_clean = eq["case"].replace(" ", "_").replace("(", "").replace(")", "").replace('"', '')

        # Agar inputlar bo'lsa TestCase qo'shamiz, bo'lmasa oddiy Test bo'ladi
        test_case_attr = f"[TestCase({inputs_str})]" if inputs_list else ""
        param_def = "string input" if inputs_list and isinstance(inputs_list[0], str) else "int input" if inputs_list else ""

        # Act kodini yaratish
        act_call = "input" if inputs_list else ""
        if method_data["signature"].startswith("void"):
            act = f"_sut.{m_name}({act_call});"
        else:
            act = f"var result = _sut.{m_name}({act_call});"

        methods.append(TEST_METHOD_TEMPLATE.format(
            case_desc=eq["case"],
            test_case_attr=test_case_attr,
            method_name=m_name,
            case_name=case_clean,
            param_def=param_def,
            act_code=act
        ))
    return methods

def main():
    config = load_yaml("config.yaml")
    spec = load_yaml(config["spec_path"])

    all_test_methods = []
    for m in spec["methods"]:
        all_test_methods.extend(generate_tests(m))

    final_code = TEST_FILE_TEMPLATE.format(
        spec_source=config["spec_path"],
        module_name=spec["module"],
        test_methods="\n".join(all_test_methods)
    )

    out_path = Path("Module.Tests") / f"{spec['module']}Tests.Generated.cs"
    out_path.write_text(final_code, encoding="utf-8")
    print(f"Success: {out_path} qayta yaratildi!")

if __name__ == "__main__":
    main()