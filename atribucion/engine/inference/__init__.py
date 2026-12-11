# ARKHE-ZERO - CC BY-NC-ND 4.0 - (c) ARKHE-ZERO - 51% Humano / 49% IA - https://github.com/MarcoValdovinos/kronos-protocol
"""═══════════════════════════════════════════════════════
  ◢◤◥◣   K R O N O S   ·   A R K H E   ·   Z E R O   ◥◣◢◤
  ◯_●                                                 ◯_●
 
  [ 51% HUMANO ]  [ 49% IA ]  [ 100% REAL ]
 
  "El legado no se hereda. Se firma."
 ═══════════════════════════════════════════════════════"""

"""
Atribución Engine — Inferencia.

Soberanía computacional: el motor corre en el nodo del ciudadano.
Local-first, con fallback a APIs remotas solo si el usuario lo autoriza.

Módulos:
    local/     → llama.cpp, Ollama, MLX, vLLM
    fallback/  → OpenAI, Anthropic, Gemini (solo si se autoriza)
    router.py  → Decide local vs remoto según política
    quantize.py → Cuantización de modelos

Uso:
    from engine.inference import InferenceRouter, InferenceConfig

    router = InferenceRouter(InferenceConfig(policy="local-first"))
    response = await router.generate("Hola, ¿cómo estás?")
"""

from engine.inference.router import InferenceConfig, InferenceRouter, InferencePolicy

__version__ = "0.1.0"

__all__ = ["InferenceConfig", "InferenceRouter", "InferencePolicy"]
