#!/usr/bin/env python3
"""Generates the Karabiner rules for an AstroNvim-style leader, only inside Orca.

Edit MAPS and run: python3 ~/.config/karabiner/orca-astronvim.py
It updates its own rule in karabiner.json and leaves the others alone.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "Orca: leader estilo AstroNvim (option+espacio)"
TIMEOUT_MS = 4000
HYPER = "cmd ctrl opt shift"

# group -> {key: (shortcut Orca receives, menu text)}; ">x" opens group x
MAPS = {
    "": {
        "e": ("cmd shift e", "explorador"),
        "o": ("cmd shift 0", "foco en workspaces"),
        "w": ("cmd s", "guardar"),
        "n": ("cmd shift m", "archivo nuevo (markdown)"),
        "c": ("opt c", "cerrar pestaña"),
        "q": ("opt q", "cerrar panel"),
        "h": (HYPER + " h", "dashboard de agentes"),
        "|": ("cmd d", "dividir a la derecha"),
        "\\": ("cmd shift d", "dividir abajo"),
        "[": ("cmd shift [", "pestaña anterior"),
        "]": ("cmd shift ]", "pestaña siguiente"),
        "space": ("opt spacebar", "abrir Gemini"),
        "a": (">a", "+IA"),
        "b": (">b", "+pestañas"),
        "f": (">f", "+buscar"),
        "g": (">g", "+git"),
        "l": (">l", "+lenguaje"),
        "p": (">p", "+plugins"),
        "t": (">t", "+terminal"),
        "u": (">u", "+interfaz"),
    },
    "a": {
        "c": (HYPER + " c", "nuevo Claude"),
        "n": ("cmd opt t", "nuevo agente por defecto"),
        "s": (HYPER + " s", "enviar notas de review al agente"),
        "b": ("cmd opt c", "copiar contexto del archivo"),
    },
    "b": {
        "b": ("ctrl tab", "pestaña reciente"),
        "p": ("cmd shift [", "anterior"),
        "n": ("cmd shift ]", "siguiente"),
        "d": ("opt c", "cerrar"),
        "C": ("cmd opt w", "cerrar todas las del editor"),
        "R": ("cmd r", "renombrar"),
        "|": ("cmd d", "dividir a la derecha"),
        "\\": ("cmd shift d", "dividir abajo"),
    },
    "f": {
        "f": ("cmd p", "archivos"),
        "w": ("cmd shift f", "texto en archivos"),
        "b": ("cmd k", "pestañas y workspaces"),
        "s": ("cmd k", "buscar en todo"),
        "l": ("cmd f", "texto en la vista actual"),
    },
    "g": {
        "g": ("cmd shift g", "control de codigo"),
        "t": ("cmd shift g", "estado"),
        "d": (HYPER + " d", "ver cambios del archivo"),
        "p": (HYPER + " p", "checks del PR"),
    },
    "l": {
        "G": ("cmd shift s", "simbolos del workspace"),
    },
    "p": {
        "s": ("cmd opt x", "plugins de Orca"),
    },
    "t": {
        "f": ("cmd opt a", "terminal flotante"),
        "h": ("cmd shift d", "terminal abajo"),
        "v": ("cmd d", "terminal a la derecha"),
        "t": ("cmd t", "terminal en pestaña"),
    },
    "u": {
        "w": ("opt z", "ajuste de linea"),
        "Z": ("cmd shift return", "maximizar panel (zen)"),
        "b": ("cmd b", "barra izquierda"),
        "r": ("cmd l", "barra derecha"),
    },
}

MODS = {"cmd": "left_command", "ctrl": "left_control", "opt": "left_option", "shift": "left_shift"}
KEYS = {"[": "open_bracket", "]": "close_bracket", "\\": "backslash", "return": "return_or_enter", "tab": "tab", "space": "spacebar"}
VAR, MENU = "orca_leader", "orca_leader_menu"
APP = {"type": "frontmost_application_if", "bundle_identifiers": [r"^com\.stablyai\.orca$"]}
STATE = {g: i + 1 for i, g in enumerate(MAPS)}  # 0 = inactive


def var(v): return {"set_variable": {"name": VAR, "value": v}}
def menu(t): return {"set_notification_message": {"id": MENU, "text": t}}
def cond(g): return [APP, {"type": "variable_if", "name": VAR, "value": STATE[g]}]
ACTIVE = [{"type": "variable_unless", "name": VAR, "value": 0}]
RESET = [var(0), menu("")]


def timed(rule):
    """Closes the menu if no other key follows."""
    rule["to_delayed_action"] = {"to_if_invoked": RESET}
    rule["parameters"] = {"basic.to_delayed_action_delay_milliseconds": TIMEOUT_MS}
    return rule


def text(g):
    return "\n".join(["<leader>" + g] + [f"{k}  {d}" for k, (_, d) in MAPS[g].items()])


def chord(s):
    *mods, key = s.split()
    out = {"key_code": KEYS.get(key, key)}
    if mods: out["modifiers"] = [MODS[m] for m in mods]
    return out


def source(k):
    if k == "|": return "backslash", ["shift"]
    if k.isalpha() and k.isupper(): return k.lower(), ["shift"]
    return KEYS.get(k, k), []


def build():
    rules = [timed({
        "type": "basic", "conditions": [APP, {"type": "variable_if", "name": VAR, "value": 0}],
        "from": {"key_code": "spacebar", "modifiers": {"mandatory": ["option"], "optional": ["caps_lock"]}},
        "to": [var(STATE[""]), menu(text(""))],
    })]
    for g, keys in MAPS.items():
        for k, (action, _) in keys.items():
            code, mods = source(k)
            for extra in ([], ["option"]):  # also match while option is still held
                rule = {"type": "basic", "conditions": cond(g),
                        "from": {"key_code": code, "modifiers": {"mandatory": mods + extra, "optional": ["caps_lock"]}}}
                if action.startswith(">"):
                    sub = action[1:]
                    rule["to"] = [var(STATE[sub]), menu(text(sub))]
                    timed(rule)
                else:
                    rule["to"] = RESET + [chord(action)]
                rules.append(rule)
    anymods = {"optional": ["any"]}
    for side in ("left", "right"):
        for m in ("shift", "option"):  # these do not interrupt the sequence
            rules.append(timed({"type": "basic", "conditions": ACTIVE,
                                "from": {"key_code": f"{side}_{m}", "modifiers": anymods},
                                "to": [{"key_code": f"{side}_{m}"}]}))
        for m in ("command", "control"):  # these cancel it and still work
            rules.append({"type": "basic", "conditions": ACTIVE,
                          "from": {"key_code": f"{side}_{m}", "modifiers": anymods},
                          "to": RESET + [{"key_code": f"{side}_{m}"}]})
    # escape or an unmapped key: cancel without typing anything
    rules.append({"type": "basic", "conditions": [APP] + ACTIVE,
                  "from": {"any": "key_code", "modifiers": anymods}, "to": RESET})
    return {"description": NAME, "manipulators": rules}


def save(path, data):
    with open(path, "w") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


if __name__ == "__main__":
    rule = build()
    save(os.path.join(HERE, "assets/complex_modifications/orca-astronvim.json"),
         {"title": "Orca estilo AstroNvim", "rules": [rule]})
    path = os.path.join(HERE, "karabiner.json")
    if os.path.exists(path):
        with open(path) as f: conf = json.load(f)
    else:
        conf = {"profiles": [{"name": "Default profile", "selected": True,
                              "virtual_hid_keyboard": {"keyboard_type_v2": "ansi"}}]}
    prof = next((p for p in conf["profiles"] if p.get("selected")), conf["profiles"][0])
    lst = prof.setdefault("complex_modifications", {}).setdefault("rules", [])
    lst[:] = [r for r in lst if r.get("description") != NAME] + [rule]
    save(path, conf)
    print(f"{len(rule['manipulators'])} rules written to {path}")
