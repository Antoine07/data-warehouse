const fs = require('node:fs');
const path = require('node:path');
const { Marp } = require('@marp-team/marp-core');

const docs = path.join(__dirname, '..', 'docs');
const sandbox = path.join(__dirname, '..', 'sandbox');
const marp = new Marp({ html: true, inlineSVG: false });
const preparatory = [
  {
    id: 'duckdb',
    title: 'DuckDB · Du fichier CSV à l’analyse SQL',
    quizTitle: 'DuckDB',
    label: 'Support préparatoire',
    objective: 'Comprendre le rôle de DuckDB dans un entrepôt et retrouver une vente après le traitement.',
    next: { title: 'Passer au support Pytest et DuckDB', href: 'pytest_duckdb.html' },
  },
  {
    id: 'pytest_duckdb',
    title: 'Pytest et DuckDB · Tester le nettoyage des données',
    quizTitle: 'Pytest et DuckDB',
    label: 'Support préparatoire',
    objective: 'Écrire des tests courts et vérifier les opérations d’un nettoyage de données.',
    introductionSlides: 2,
    slidesPerExercise: 1,
    next: { title: 'Revenir aux supports préparatoires', href: 'index.html#supports-preparatoires' },
  },
  {
    id: 'ventes_postgres',
    title: 'pandas et PostgreSQL · Du registre de ventes au data mart',
    quizTitle: 'pandas et PostgreSQL',
    label: 'Support préparatoire',
    objective: 'Charger six ventes dans PostgreSQL et construire des indicateurs par produit.',
    introductionSlides: 1,
    slidesPerExercise: 2,
    next: { title: 'Passer au support ETL et ELT', href: '04_delivery_elt.html' },
  },
  {
    id: '04_delivery_elt',
    title: 'ETL et ELT · Du registre au bilan du matin',
    quizTitle: 'ETL et ELT',
    label: 'Support préparatoire',
    objective: 'Construire et tester un bilan par tournée en 12 exercices, de pandas à l’ELT dans DuckDB.',
    next: { title: 'Revenir aux supports préparatoires', href: 'index.html#supports-preparatoires' },
  },
];

const chapters = [
  {
    id: '01_besoin_metier',
    title: 'Le besoin métier',
    label: 'Jour 1 · Transport et logistique',
    introductionSlides: 2,
    objective: 'Comparer quatre livraisons à la main, puis retrouver les coûts et la ponctualité en SQL.',
  },
  {
    id: '02_modeliser',
    title: 'Le schéma en étoile',
    label: 'Modélisation dimensionnelle',
    objective: 'Organiser les faits et les dimensions autour d’une ligne par livraison.',
  },
  {
    id: '03_preparer_donnees',
    title: 'Nettoyer et préparer les données',
    label: 'Préparation des données',
    objective: 'Transformer un lot multisource en livraisons préparées et en rejets justifiés.',
  },
];

function escapeHtml(text) {
  return text.replace(/[&<>"']/g, character => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
  })[character]);
}

function includeExercises(markdown) {
  const links = /^\[Énoncé de l’exercice\]\(\.\.\/\.\.\/sandbox\/exercices\/([a-z0-9_/-]+)\/README\.md\)$/gm;
  return markdown.replace(links, (_, directory) => {
    const folder = path.join(sandbox, 'exercices', directory);
    const instructions = fs.readFileSync(path.join(folder, 'README.md'), 'utf8')
      .replace(/^#{1,2} [^\n]+\n+/, '').trim();
    const reference = path.join(sandbox, 'corrections', directory);
    const testCorrection = path.join(path.dirname(reference), `test_${path.basename(reference)}.py`);
    const correctionPath = [reference + '.md', path.join(reference, 'README.md'), reference + '.py', testCorrection]
      .find(file => fs.existsSync(file));
    let correction = '';
    if (correctionPath) {
      const fileContent = fs.readFileSync(correctionPath, 'utf8');
      const solution = correctionPath.endsWith('.py')
        ? `\`\`\`python\n${fileContent.trim()}\n\`\`\``
        : fileContent.replace(/^# [^\n]+\n+/, '').trim();
      correction = `\n\n<details><summary>Correction</summary>\n\n${solution}\n\n</details>`;
    }
    return `**Dossier de l’exercice** · \`sandbox/exercices/${directory}/\`\n\n${instructions}${correction}`;
  });
}

function checkChapterRhythm(titles, source, { introductionSlides = 0, slidesPerExercise = 3 }, kind) {
  const isQuiz = title => /^QCM\b/.test(title);
  if (kind === 'quiz') {
    if (!titles.every(isQuiz)) throw new Error(`Seules les questions du QCM sont attendues dans ${source}.`);
    return;
  }

  const introduction = titles.slice(0, introductionSlides);
  const lessons = titles.slice(introductionSlides);
  const firstQuiz = lessons.findIndex(isQuiz);
  const hasQuiz = firstQuiz >= 0;
  const practice = hasQuiz ? lessons.slice(0, firstQuiz) : lessons;
  if (introduction.some(title => /^(Exercice|QCM)\b/.test(title)) ||
      hasQuiz !== (kind === 'chapter') ||
      practice.length < slidesPerExercise || practice.length % slidesPerExercise !== 0 ||
      practice.some((title, index) =>
        /^Exercice\b/.test(title) !== ((index + 1) % slidesPerExercise === 0)) ||
      (hasQuiz && !lessons.slice(firstQuiz).every(isQuiz))) {
    throw new Error(`Rythme incorrect dans ${source} (introduction éventuelle et ${slidesPerExercise} carte(s) par exercice). Vérifiez la place des QCM.`);
  }
}

function renderQuiz(content, number) {
  const correction = content.match(/<details><summary>Réponse expliquée<\/summary>[\s\S]*?<\/details>\s*$/);
  if (!correction) throw new Error(`Réponse expliquée manquante pour le QCM de la carte ${number}.`);
  return `            <div class="qcm-layout">
              <div class="prose qcm-prompt">
${content.slice(0, correction.index).trim()}
              </div>
              <aside class="prose qcm-answer-card" aria-labelledby="qcm-feedback-${number}">
                <h3 id="qcm-feedback-${number}">Retour sur votre réponse</h3>
${correction[0].trim()}
              </aside>
            </div>`;
}

function renderChapter(chapter, nextChapter, kind = 'chapter') {
  const source = `supports/${chapter.id}.md`;
  const document = marp.render(includeExercises(fs.readFileSync(path.join(docs, source), 'utf8')));
  const sections = Array.from(document.html.matchAll(/<section\b[^>]*>([\s\S]*?)<\/section>/g), match => match[1]);
  if (!sections.length) throw new Error(`Aucune slide dans ${source}`);

  const titles = sections.map((section, index) => {
    const title = section.match(/<h[1-6][^>]*>([\s\S]*?)<\/h[1-6]>/)?.[1];
    return title ? title.replace(/<[^>]*>/g, '') : `Slide ${index + 1}`;
  });
  checkChapterRhythm(titles, source, chapter, kind);
  const count = sections.length;
  const isPreparatory = kind !== 'chapter';
  const isQuiz = kind === 'quiz';
  const theme = isPreparatory ? ` data-prep-theme="${chapter.theme ?? chapter.id}"` : '';
  const itemLabel = isQuiz ? 'Question' : 'Slide';
  const itemsLabel = isQuiz ? 'questions' : 'slides';
  const title = escapeHtml(chapter.title);
  const label = escapeHtml(chapter.label);
  const nextTitle = nextChapter ? escapeHtml(nextChapter.title) : 'Revenir au parcours';
  const nextLink = nextChapter?.href ?? (nextChapter ? `${nextChapter.id}.html` : 'index.html#parcours');

  const outline = titles.map((slideTitle, index) => {
    const number = index + 1;
    const active = index === 0 ? ' aria-current="step"' : '';
    return `              <a class="slide-link" href="#slide-${number}" data-slide-link="${number}"${active}><small>${String(number).padStart(2, '0')}</small><span>${slideTitle}</span></a>`;
  }).join('\n');

  const slides = sections.map((section, index) => {
    const number = index + 1;
    const cardType = /^Exercice\b/.test(titles[index]) ? ' exercise' : /^QCM\b/.test(titles[index]) ? ' qcm' : '';
    const content = section
      .replace(/\b(href|src)="([^"]+)"/g, (attribute, name, url) => {
        if (/^(?:[a-z][a-z\d+.-]*:|[\/#])/i.test(url)) return attribute;
        return `${name}="${path.posix.join(path.posix.dirname(source), url)}"`;
      })
      .replace(/<pre>/g, '<pre tabindex="0">')
      .replace(/<table>/g, '<div class="table-wrap" tabindex="0"><table>')
      .replace(/<\/table>/g, '</table></div>');
    const body = cardType === ' qcm' ? renderQuiz(content, number) : `            <div class="prose">
${content.trim()}
            </div>`;
    const nextAction = number === count ? `
            <div class="chapter-end"><a class="button primary" href="${nextLink}">${nextTitle} →</a></div>` : '';
    return `          <article class="slide-card${cardType}" id="slide-${number}" aria-labelledby="slide-label-${number}"${index > 0 ? ' hidden' : ''}>
            <p class="question-kicker" id="slide-label-${number}">${label} <span class="pill">${number} / ${count}</span></p>
${body}${nextAction}
          </article>`;
  }).join('\n');

  const html = `<!doctype html>
<html lang="fr">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#f7f8f2">
  <title>${title} · Data Warehouse</title>
  <link rel="stylesheet" href="assets/site.css">
  <link rel="stylesheet" href="assets/slides.css">
  <link rel="stylesheet" href="assets/diagrams.css">
  <noscript><style>
    .slide-card[hidden]{display:block!important}.slide-card{margin-bottom:24px}
    .card-controls,.deck-toolbar,.progress-line,#progress{display:none!important}
  </style></noscript>
</head>
<body class="deck-page" data-deck="${chapter.id}"${theme}${isQuiz ? ' data-quiz-deck' : ''}>
  <a class="skip-link" href="#contenu">Aller au contenu</a>
  <header class="site-header">
    <a class="brand" href="index.html"><span class="brand-icon" aria-hidden="true">dw.</span> Data Warehouse</a>
    <nav class="header-actions" aria-label="Navigation principale">
      ${isPreparatory
        ? '<a class="back-link" href="index.html#supports-preparatoires">Supports préparatoires</a>'
        : '<a class="back-link" href="index.html#parcours">Le cours</a>'}
      <a class="back-link" href="index.html#atelier">Bac à sable</a>
    </nav>
  </header>
  <main class="learning-main" id="contenu">
    <div class="page-heading">
      <div><p class="eyebrow">${label}</p><h1>${title}</h1><p>${escapeHtml(chapter.objective)}</p></div>
      <span class="chapter-count">${count} ${itemsLabel}</span>
    </div>
    <div class="deck-toolbar">
      <div class="mode-switch" role="group" aria-label="Mode d’affichage">
        <button id="mode-slides" aria-pressed="true">Slides</button>
        <button id="mode-reading" aria-pressed="false">Lecture continue</button>
      </div>
      <div class="toolbar-actions">
        <button class="text-button mobile-only" id="toggle-outline" aria-expanded="false" aria-controls="outline">Sommaire</button>
        <button class="text-button" id="fullscreen">Plein écran</button>
        <button class="text-button" id="print">Imprimer / PDF</button>
      </div>
    </div>
    <div class="progress-line"><span id="position" role="status" aria-live="polite">${itemLabel} 1 sur ${count}</span><span id="progress-label">${Math.round(100 / count)} %</span></div>
    <progress id="progress" max="${count}" value="1" aria-label="Progression du chapitre"></progress>
    <div class="learning-layout">
      <aside class="sidebar" id="outline">
        <p class="sidebar-title">DANS CE CHAPITRE</p>
        <nav class="slide-list" aria-label="Sommaire des slides">
${outline}
        </nav>
        <a class="source-link" href="${source}" download>Support Markdown ↓</a>
      </aside>
      <div class="content-column">
        <div id="slides">
${slides}
        </div>
        <nav class="card-controls" aria-label="Navigation des slides">
          <button class="button" id="previous" disabled>← Précédente</button>
          <span class="page-number" id="page-number" aria-hidden="true">01 / ${count}</span>
          <button class="button primary" id="next">Suivante →</button>
        </nav>
      </div>
    </div>
  </main>
  <footer class="site-footer"><span>Data Warehouse · Satom IT &amp; Learning Solutions</span></footer>
  <script src="assets/slides.js" defer></script>
  <script src="assets/qcm.js" defer></script>
</body>
</html>
`;

  fs.writeFileSync(path.join(docs, `${chapter.id}.html`), html);
  console.log(`${chapter.title} — ${count} ${itemsLabel}`);
}

preparatory.forEach(chapter => {
  renderChapter(chapter, chapter.next, 'preparatory');
  renderChapter({
    id: `qcm_${chapter.id}`,
    title: `QCM · ${chapter.quizTitle}`,
    label: 'QCM préparatoire',
    objective: 'Choisissez une réponse par question, puis lisez l’explication après validation.',
    theme: chapter.id,
  }, { title: 'Revenir au support', href: `${chapter.id}.html` }, 'quiz');
});
const project = { title: 'Ouvrir le projet de synthèse', href: 'index.html#projet-dashboard' };
chapters.forEach((chapter, index) => renderChapter(chapter, chapters[index + 1] ?? project));
