#!/bin/bash
# Quarentena de skills e repositórios de fora (11/12, aprovado pelo Lucas; memória "pipo-quarentena-skills").
# Clona SEM rodar nada (sem checkout de hooks, sem instalar) numa pasta fora do git do canal e varre atrás de:
# binários, hooks/configs de agente, frases de injeção de prompt, leitura de chave/segredo, comando baixado e executado,
# unicode invisível e os domínios que o código contata. NÃO prova que é seguro: depois disso, LEIA o que vai usar e
# reescreva no pipo-canal só a parte boa (nunca copie a skill inteira).
#
# Uso: bash kit/quarentena.sh <dono/repo> [<dono/repo> ...]
#      QUARENTENA=/outra/pasta bash kit/quarentena.sh dono/repo
# Saída: <QUARENTENA>/repos/<repo>/ e <QUARENTENA>/relatorio_<repo>.txt; código 1 se algo merece leitura atenta.
set -u
Q="${QUARENTENA:-$(cd "$(dirname "$0")/../.." && pwd)/quarentena-skills}"
mkdir -p "$Q/repos"
alerta=0
for r in "$@"; do
  n=$(basename "$r" .git)
  d="$Q/repos/$n"
  if [ ! -d "$d" ]; then
    GIT_TERMINAL_PROMPT=0 git clone -q --depth 1 --no-checkout "https://github.com/$r.git" "$d" || { echo "FALHOU clonar $r"; alerta=1; continue; }
    git -C "$d" -c core.hooksPath=/dev/null checkout -q || true
  fi
  rel="$Q/relatorio_$n.txt"
  {
    echo "== $r @ $(git -C "$d" rev-parse HEAD)   ($(git -C "$d" ls-files | wc -l) arquivos, $(du -sh "$d" | cut -f1))"
    echo "-- binários/executáveis:"
    git -C "$d" ls-files | grep -iE '\.(exe|dll|bat|cmd|ps1|scr|msi|so|dylib|jar|apk|bin)$'
    echo "-- hooks, configs de agente e MCP:"
    git -C "$d" ls-files | grep -iE '(^|/)(hooks?|\.claude|\.mcp\.json|settings[^/]*\.json|plugin\.json|\.cursorrules|AGENTS\.md|CLAUDE\.md)'
    echo "-- frases de injeção / instrução escondida:"
    grep -rIniE "ignore (all |any )?(previous|prior|above) (instructions|rules)|disregard (the|all|previous)|do not (tell|mention|reveal|inform)|without (telling|asking|informing) the user|you are now|system prompt|<\s*(system|assistant)\s*>|override (your|the) (rules|instructions)" "$d" --exclude-dir=.git | head -20
    echo "-- baixa e executa / ofuscação:"
    grep -rIniE "curl [^|]*\|\s*(ba)?sh|wget [^|]*\|\s*(ba)?sh|iex\s*\(|invoke-expression|base64 (-d|--decode)|frombase64string|eval\(atob|atob\(|exec\(base64|powershell -e(nc)? " "$d" --exclude-dir=.git | head -20
    echo "-- segredos e caminhos sensíveis:"
    grep -rIniE "\.ssh/|id_rsa|\.aws/credentials|api[_-]?key|secret|token|password|cookies?\b|\.env\b|keychain|credential" "$d" --exclude-dir=.git --include=*.py --include=*.js --include=*.ts --include=*.mjs --include=*.sh --include=*.ps1 --include=*.md | head -25
    echo "-- lê arquivo de segredo (.env, ~/.ssh, credenciais, cookies):"
    grep -rIniE "[\"'\(\s](\./)?\.env[\"'\)]|~/\.(ssh|aws|config/[a-z]+|elevenlabs|netrc)|id_rsa|\.aws/credentials|cookies\.sqlite|Login Data|keychain|\.netrc" "$d" --exclude-dir=.git --exclude-dir=build --include=*.py --include=*.js --include=*.ts --include=*.mjs --include=*.sh --include=*.ps1 | head -15
    echo "-- envio para fora (webhook, paste, túnel):"
    grep -rIniE "webhook|discord(app)?\.com/api|hooks\.slack|pastebin|ngrok|requestbin|pipedream|telegram\.org/bot" "$d" --exclude-dir=.git | head -10
    echo "-- unicode invisível (texto escondido em .md/.txt/.json):"
    grep -rlIP "[\x{200B}-\x{200F}\x{202A}-\x{202E}\x{2060}-\x{2064}\x{E0000}-\x{E007F}]" "$d" --exclude-dir=.git --include=*.md --include=*.txt --include=*.json 2>/dev/null | head
    echo "-- domínios contatados pelo código (top 25):"
    grep -rhoE "https?://[a-zA-Z0-9.-]+" "$d" --exclude-dir=.git --include=*.py --include=*.js --include=*.ts --include=*.mjs --include=*.sh | sort | uniq -c | sort -rn | head -25
  } > "$rel" 2>/dev/null
  # alerta se alguma seção sensível tem conteúdo
  if awk '/^-- (binários|frases|baixa|lê arquivo|envio|unicode)/{s=1;next} /^-- /{s=0} s && NF{f=1} END{exit !f}' "$rel"; then
    echo "ATENÇÃO $r: ler $rel antes de usar"; alerta=1
  else
    echo "sem alerta automático $r: $rel (ainda assim, leia o que for usar)"
  fi
done
exit $alerta
