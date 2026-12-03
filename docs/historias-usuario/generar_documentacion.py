from __future__ import annotations

import html
import re
import unicodedata
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "docs" / "trello" / "README.md"
OUTPUT = Path(__file__).resolve().parent
CARDS = OUTPUT / "fichas"
FIBONACCI = (1, 2, 3, 5, 8, 13)

STOP_WORDS = {
    "a", "al", "al", "ante", "articulo", "como", "con", "crear", "de", "del",
    "desde", "el", "en", "es", "esta", "este", "existe", "ha", "implementar",
    "la", "las", "los", "mediante", "para", "por", "que", "se", "segun", "su",
    "sobre", "un", "una", "y", "o", "ser", "sistema", "usuario", "cada",
    "incluye", "incluyen", "permite", "permite", "retorna", "recibe", "obtener",
    "usar", "uso", "resultado", "datos", "proceso", "servicio", "informacion",
}

EPIC_HINTS = {
    1: ("app/services/article", "app/http/controllers", "app/http/requests", "app/models/article", "tests/unit/services/article"),
    2: ("app/models/analysis", "app/jobs", "app/http/controllers", "routes", "tests/feature/api"),
    3: ("app/services/verification", "app/models/claim", "app/jobs/extract", "tests/unit/services/verification"),
    4: ("app/contracts/classifier", "app/services/ai", "app/jobs/classify", "ml_service", "tests/unit/services/ai"),
    5: ("app/contracts/factcheck", "app/services/factcheck", "app/jobs/verify", "tests/unit/services/factcheck"),
    6: ("app/contracts/search", "app/services/search", "app/jobs/search", "tests/unit/services/search"),
    7: ("app/services/source", "app/models/source", "tests/unit/services/source"),
    8: ("app/contracts/analyst", "app/services/ai", "tests/unit/services/ai"),
    9: ("app/services/scoring", "app/models/score", "tests/unit/services/scoring"),
    10: ("config/queue", "app/jobs", "app/actions/startanalysis", "tests/unit/jobs"),
    11: ("routes", "app/http/resources", "app/http/controllers", "app/http/requests", "tests/feature/api"),
    12: ("database/migrations", "app/models", "tests/feature/database"),
    13: ("tests",),
    15: ("app/http/controllers", "routes", "frontend/src", "tests/feature/api"),
    16: (".github/workflows", "docker-compose",),
    17: ("frontend/src",),
    18: ("app/services/auth", "app/http/controllers", "app/http/requests", "app/models/user", "routes", "frontend/src"),
    19: ("app/services/ocr", "app/http/controllers", "ocr_service", "frontend/src", "tests/feature/api/ocrapi"),
    20: ("app/services/source/sourceprofileservice", "app/http/controllers", "tests/feature/api/sourceprofile"),
    23: ("app/http/controllers", "app/services/report", "app/http/resources", "tests/feature/api/report"),
    24: ("app/http/controllers", "routes", "public/api-docs", "tests/feature/api/publicapi"),
}

STORY_SOURCE_HINTS = {
    "EP1-HU1": "app/Http/Controllers/Api/ArticleController.php",
    "EP2-HU1": "app/Models/Analysis.php",
    "EP2-HU2": "app/Models/Analysis.php",
    "EP3-HU1": "app/Models/Claim.php",
    "EP10-HU10": "config/queue.php",
    "EP11-HU1": "routes/api.php",
    "EP11-HU2": "app/Http/Controllers/Api/ArticleController.php",
    "EP11-HU3": "app/Http/Controllers/Api/ArticleAnalysisController.php",
    "EP11-HU4": "app/Http/Controllers/Api/AnalysisController.php",
    "EP17-HU1": "frontend/src/app/app.config.ts",
    "EP19-HU1": "app/Http/Controllers/Api/OcrController.php",
    "EP24-HU1": "app/Http/Controllers/Api/ApiKeyController.php",
}

STORY_FOCUS_HINTS = {
    "EP1-HU1": "store validated url ingest",
    "EP10-HU10": "redis driver connection retry_after queue",
    "EP11-HU1": "route prefix v1",
}

STORY_LINE_ANCHORS = {
    "EP11-HU1": "Route::prefix('v1')",
}

COMPLEXITY_KEYWORDS = {
    13: ("ejecutar bert en paralelo", "pipeline completo", "orquestacion completa", "integracion end-to-end"),
    8: ("google identity", "microservicio", "gemini", "bert", "redis queue", "paddleocr", "fallback", "cuotas", "borrar mi cuenta", "paralelo"),
    5: ("score", "pagin", "informe", "export", "autentic", "evidencia", "clasific", "provider", "proveedor", "oauth", "perfil", "historial"),
    3: ("endpoint", "api", "persist", "valid", "error", "extraer", "reintento", "servicio", "modelo", "recurso", "estado", "consulta", "normaliz", "claim", "job", "tabla", "fuente", "articulo", "ingresar", "crear"),
}


@dataclass
class Story:
    identifier: str
    title: str
    epic: int
    text: str


def normalize(value: str) -> str:
    value = unicodedata.normalize("NFKD", value.lower())
    return "".join(char for char in value if not unicodedata.combining(char))


def words(value: str) -> set[str]:
    value = re.sub(r"([a-z])([A-Z])", r"\1 \2", value)
    result = set(re.findall(r"[a-z0-9]+", normalize(value)))
    return {word for word in result if len(word) > 1 and word not in STOP_WORDS}


def source_files() -> list[Path]:
    included = ("app", "routes", "database", "config", "tests", "ml_service", "ocr_service", "frontend/src", ".github/workflows", "public/api-docs")
    extensions = {".php", ".py", ".ts", ".html", ".yml", ".yaml", ".json", ".sql"}
    files = []
    for folder in included:
        path = ROOT / folder
        if path.exists():
            files.extend(file for file in path.rglob("*") if file.is_file() and file.suffix.lower() in extensions)
    for pattern in ("docker-compose*.yml", "docker-compose*.yaml"):
        files.extend(ROOT.glob(pattern))
    return sorted(set(files))


@lru_cache(maxsize=None)
def source_content(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")


@lru_cache(maxsize=None)
def source_words(path: Path) -> set[str]:
    content = re.sub(r"([a-z])([A-Z])", r"\1 \2", source_content(path))
    return words(content)


def parse_stories() -> list[Story]:
    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    stories: list[Story] = []
    epic = 0
    current: Story | None = None
    for line in lines:
        epic_match = re.match(r"^### EP(\d+)\s+[—-]", line)
        if epic_match:
            epic = int(epic_match.group(1))
        story_match = re.match(r"^#### (EP\d+-HU\d+) [—-] (.+)$", line)
        if story_match:
            if current:
                stories.append(current)
            current = Story(story_match.group(1), story_match.group(2).strip(), epic, "")
        elif current:
            current.text += line + "\n"
    if current:
        stories.append(current)
    return stories


def epic_score(path: str, epic: int) -> float:
    normalized_path = normalize(path.replace("\\", "/"))
    hints = EPIC_HINTS.get(epic, ())
    return max((len(hint) / 18 for hint in hints if normalize(hint) in normalized_path), default=0.0)


def choose_source(story: Story, files: list[Path]) -> tuple[Path, list[str], int]:
    title_tokens = words(story.title)
    all_tokens = title_tokens | words(story.text)
    preferred_source = STORY_SOURCE_HINTS.get(story.identifier)
    if preferred_source:
        path = ROOT / preferred_source
        if not path.is_file():
            raise RuntimeError(f"No existe la evidencia configurada para {story.identifier}: {preferred_source}")
        candidate_files = [path]
    else:
        candidate_files = files
    candidates = []
    for path in candidate_files:
        relative = path.relative_to(ROOT).as_posix()
        try:
            content = source_content(path)
            content_tokens = source_words(path)
        except OSError:
            continue
        path_tokens = words(relative)
        relevant = title_tokens & (path_tokens | content_tokens)
        all_overlap = all_tokens & content_tokens
        is_test = "tests/" in relative.lower()
        score = (len(title_tokens & path_tokens) * 5) + (len(relevant) * 2.5) + min(len(all_overlap), 12) * 0.4
        score += epic_score(relative, story.epic) * 5
        if is_test and story.epic != 13:
            score -= 10
        if not is_test and story.epic == 13:
            score -= 5
        candidates.append((score, path, content))
    if not candidates:
        raise RuntimeError(f"No se encontraron archivos de código para {story.identifier}")
    candidates.sort(key=lambda item: (-item[0], str(item[1])))
    _, path, content = candidates[0]
    lines = content.splitlines()
    focus_tokens = title_tokens | (all_tokens - title_tokens)
    best_start = 0
    best_score = -1
    window = min(12, max(1, len(lines)))
    focus_tokens |= words(STORY_FOCUS_HINTS.get(story.identifier, ""))
    anchor = STORY_LINE_ANCHORS.get(story.identifier)
    anchor_index = next((index for index, line in enumerate(lines) if anchor and anchor in line), None)
    starts = (
        [max(0, min(anchor_index - 3, len(lines) - window))]
        if anchor_index is not None
        else range(max(1, len(lines) - window + 1))
    )
    for start in starts:
        block = lines[start:start + window]
        meaningful_lines = [
            line for line in block
            if line.strip()
            and not line.lstrip().startswith(("use ", "import ", "namespace ", "//", "/*", "*", "#", "<!--"))
        ]
        snippet_words = words(" ".join(meaningful_lines))
        score = len(snippet_words & title_tokens) * 4 + len(snippet_words & focus_tokens)
        if score > best_score:
            best_score = score
            best_start = start
    excerpt = lines[best_start:best_start + window]
    return path, excerpt, best_start + 1


def estimate(story: Story) -> tuple[int, int, int]:
    title = normalize(story.title)
    base = max(
        (points for points, terms in COMPLEXITY_KEYWORDS.items() if any(term in title for term in terms)),
        default=2,
    )
    if any(term in title for term in ("interfaz", "interface", "resource", "contrato", "modelo de datos")):
        base = min(base, 2)
    if any(term in title for term in ("pipeline completo", "orquestacion completa", "bert en paralelo")):
        base = 13
    base = min(FIBONACCI, key=lambda point: abs(point - base))
    uncertainty = any(term in title for term in ("provider", "proveedor", "gemini", "google", "bert", "ocr", "fact-check", "busqueda web", "fallback", "paddleocr", "microservicio", "integrar"))
    second = FIBONACCI[min(FIBONACCI.index(base) + (1 if uncertainty and base < 13 else 0), len(FIBONACCI) - 1)]
    consensus = min(FIBONACCI, key=lambda point: (abs(point - ((base + second) / 2)), point))
    return base, second, consensus


def story_parts(story: Story) -> tuple[str, str, str]:
    fields = {}
    for key in ("Como", "Quiero", "Para"):
        match = re.search(rf"^- \*\*{key}:\*\*\s*(.+)$", story.text, flags=re.MULTILINE | re.IGNORECASE)
        fields[key] = match.group(1).strip() if match else ""
    return fields["Como"], fields["Quiero"], fields["Para"]


def svg_text(text: str) -> str:
    return html.escape(text, quote=True)


def render_card(story: Story, files: list[Path]) -> str:
    source, excerpt, start_line = choose_source(story, files)
    jhojander, daniel, consensus = estimate(story)
    persona, want, benefit = story_parts(story)
    rel_path = source.relative_to(ROOT).as_posix()
    code_lines = []
    for number, line in enumerate(excerpt, start_line):
        display = line.expandtabs(4)
        if len(display) > 105:
            display = display[:102] + "..."
        y = 376 + (number - start_line) * 31
        code_lines.append(
            f'<text x="76" y="{y}" class="line">{number:>4}</text>'
            f'<text x="138" y="{y}" class="code">{svg_text(display)}</text>'
        )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="920" viewBox="0 0 1600 920" role="img" aria-labelledby="title desc">
<title id="title">{svg_text(story.identifier)} — {svg_text(story.title)}</title>
<desc id="desc">Evidencia de código y estimación Fibonacci propuesta para esta historia de usuario.</desc>
<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#0b1220"/><stop offset="1" stop-color="#172943"/></linearGradient><linearGradient id="accent"><stop stop-color="#54d6bd"/><stop offset="1" stop-color="#7aa7ff"/></linearGradient></defs>
<rect width="1600" height="920" rx="28" fill="url(#bg)"/>
<rect x="38" y="34" width="1524" height="7" rx="4" fill="url(#accent)"/>
<text x="62" y="91" class="eyebrow">FACTNODE  /  DOSSIER DE HISTORIAS DE USUARIO</text>
<text x="62" y="143" class="id">{svg_text(story.identifier)}</text>
<text x="62" y="187" class="title">{svg_text(story.title)}</text>
<text x="62" y="223" class="meta">ÉPICA EP{story.epic}  ·  Estimación relativa en puntos Fibonacci</text>
<rect x="52" y="250" width="1030" height="560" rx="18" fill="#101b2c" stroke="#30435d"/>
<text x="78" y="291" class="section">EVIDENCIA DE IMPLEMENTACIÓN</text>
<text x="78" y="322" class="file">{svg_text(rel_path)}  ·  L{start_line}–L{start_line + len(excerpt) - 1}</text>
<line x1="78" y1="339" x2="1055" y2="339" stroke="#30435d"/>
{"".join(code_lines)}
<rect x="1104" y="250" width="444" height="560" rx="18" fill="#101b2c" stroke="#30435d"/>
<text x="1132" y="291" class="section">PLANNING POKER</text>
<text x="1132" y="324" class="meta">Secuencia permitida: 1 · 2 · 3 · 5 · 8 · 13</text>
<rect x="1132" y="352" width="388" height="94" rx="12" fill="#19283c"/>
<text x="1153" y="386" class="voter">Jhojander</text><text x="1485" y="411" text-anchor="end" class="vote">{jhojander}</text>
<text x="1153" y="433" class="small">voto estimado · puntos</text>
<rect x="1132" y="462" width="388" height="94" rx="12" fill="#19283c"/>
<text x="1153" y="496" class="voter">Daniel</text><text x="1485" y="521" text-anchor="end" class="vote">{daniel}</text>
<text x="1153" y="543" class="small">voto estimado · puntos</text>
<rect x="1132" y="578" width="388" height="106" rx="12" fill="#163a3c" stroke="#54d6bd"/>
<text x="1153" y="615" class="small">CONSENSO PROPUESTO</text>
<text x="1485" y="657" text-anchor="end" class="vote consensus">{consensus}</text>
<text x="1132" y="724" class="small">Propuesta documental; no son votos reales.</text>
<text x="1132" y="750" class="small">Se aplica la regla de consenso descrita</text>
<text x="1132" y="776" class="small">en el índice de documentación.</text>
<rect x="52" y="830" width="1496" height="58" rx="12" fill="#101b2c"/>
<text x="76" y="855" class="foothead">HISTORIA</text><text x="196" y="855" class="foot">{svg_text("Como " + persona if persona else "Como (no especificado en README)")}</text>
<text x="76" y="878" class="foothead">OBJETIVO</text><text x="196" y="878" class="foot">{svg_text((want + " → " + benefit).strip(" →")[:150])}</text>
<style>
.eyebrow{{font:600 16px Arial,sans-serif;letter-spacing:2px;fill:#8fa4bf}}.id{{font:700 29px Arial,sans-serif;fill:#54d6bd}}.title{{font:700 29px Arial,sans-serif;fill:#f2f6fc}}.meta{{font:16px Arial,sans-serif;fill:#9db0c8}}.section{{font:700 18px Arial,sans-serif;letter-spacing:1px;fill:#deebfa}}.file{{font:15px Consolas,monospace;fill:#74dbc7}}.line{{font:14px Consolas,monospace;fill:#627891}}.code{{font:15px Consolas,monospace;fill:#e2ebf5}}.voter{{font:700 20px Arial,sans-serif;fill:#e2ebf5}}.vote{{font:700 35px Arial,sans-serif;fill:#70dfca}}.consensus{{fill:#9ce7a8}}.small{{font:14px Arial,sans-serif;fill:#9db0c8}}.foothead{{font:700 12px Arial,sans-serif;letter-spacing:1px;fill:#54d6bd}}.foot{{font:13px Arial,sans-serif;fill:#c4d2e3}}
</style></svg>'''


def main() -> None:
    stories = parse_stories()
    if len(stories) != 164:
        raise RuntimeError(f"Se esperaban 164 historias; se encontraron {len(stories)}")
    files = source_files()
    CARDS.mkdir(parents=True, exist_ok=True)
    toc = [
        "# Dossier de historias de usuario — FactNode",
        "",
        "> Evidencia de implementación y estimación Planning Poker para las 164 HU del catálogo Trello.",
        "",
        "## Criterio y alcance",
        "",
        "Cada ficha SVG reúne una muestra literal del repositorio (con ruta y líneas) y una propuesta de estimación Fibonacci. Las estimaciones de Jhojander y Daniel son **referenciales**, calculadas para esta documentación: no representan votos reales ni se atribuyen como decisiones históricas.",
        "",
        "## Método de estimación",
        "",
        "- Secuencia: **1, 2, 3, 5, 8, 13** puntos; se considera tamaño relativo, esfuerzo, integración, incertidumbre y criterios de aceptación.",
        "- Jhojander representa la estimación base por alcance de implementación; Daniel incorpora un escalón Fibonacci cuando el título implica proveedor externo, integración o incertidumbre técnica explícita.",
        "- El consenso es la opción Fibonacci más cercana al promedio de ambas estimaciones (en empate, la menor). No se incluyen 0, ½ ni valores fuera de la secuencia.",
        "- Los puntos no equivalen a horas. Como el README no registra velocidad histórica del equipo, no se infiere velocidad real ni se asignan puntos por una cadencia de sprint supuesta.",
        "",
        "## Resumen de consensos propuestos",
        "",
        "| Puntos Fibonacci | Historias |",
        "|---:|---:|",
    ]
    consensus_counts = {point: sum(estimate(story)[2] == point for story in stories) for point in FIBONACCI}
    toc.extend(f"| {point} | {consensus_counts[point]} |" for point in FIBONACCI)
    toc.extend((
        "",
        "## Uso de las fichas",
        "",
        "Las imágenes son SVG autónomos, escalables y con formato idéntico. La evidencia procede de líneas reales del archivo referenciado; las líneas extensas pueden acortarse para que se lean en la ficha. La HU debe leerse junto con los criterios del [catálogo Trello](../trello/README.md).",
        "",
        "## Índice",
        "",
        "| Historia | Historia de usuario | Consenso | Evidencia |",
        "|---|---|---:|---|",
    ))
    for story in stories:
        points = estimate(story)[2]
        filename = f"{story.identifier.lower()}.svg"
        card = render_card(story, files)
        (CARDS / filename).write_text(card, encoding="utf-8")
        toc.append(f"| {story.identifier} | {story.title.replace('|', '\\|')} | {points} | [Ver ficha](fichas/{filename}) |")
    toc.extend(("", f"**Total documentado:** {len(stories)} HU · **Fichas generadas:** {len(list(CARDS.glob('*.svg')))}", ""))
    (OUTPUT / "README.md").write_text("\n".join(toc), encoding="utf-8")
    print(f"Generadas {len(stories)} fichas en {CARDS}")


if __name__ == "__main__":
    main()
