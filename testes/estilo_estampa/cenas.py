"""Escolhe a classe da cena pelo campo "cena" do config."""
import importlib
ONDE = {"Estampa": "estampa", "RaioV2": "estampa2", "Confronto": "confronto", "Milon": "milon", "MilonV2": "milon", "DuasForcas": "duas_forcas"}
def cria(cfg): n = cfg.get("cena", "Estampa"); return getattr(importlib.import_module(ONDE[n]), n)(cfg)
