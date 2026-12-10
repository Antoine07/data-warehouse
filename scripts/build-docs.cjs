const fs = require('node:fs');
const path = require('node:path');
const { Marp } = require('@marp-team/marp-core');

const docs = path.join(__dirname, '..', 'docs');
const sandbox = path.join(__dirname, '..', 'sandbox');
const marp = new Marp({ html: true, inlineSVG: false });
const sectionLinks = {
  introduction: { title: 'Introduction', href: 'index.html#introduction' },
  preparatory: { title: 'Supports préparatoires', href: 'index.html#supports-preparatoires' },
  chapter: { title: 'Retour au cours', href: 'index.html' },
  tp: { title: 'TP de synthèse', href: 'index.html#tp-geneve' },
  reminder: { title: 'Rappels SQL', href: 'index.html#rappels-sql' },
  statistics: { title: 'Rappel statistique', href: 'index.html#degres-liberte' },
};

const introduction = {
  id: 'introduction',
  title: 'Introduction au Data Warehouse',
  label: 'Présentation du cours',
  objective: 'Situer les composants d’une architecture data et repérer les étapes du cours.',
  introductionSlides: 4,
};

const tpGeneve = {
  id: 'tp_geneve',
  title: 'Piloter les livraisons de colis à Genève',
  label: 'TP de synthèse · 6 h',
  objective: 'Construire et tester un ETL, charger un entrepôt en étoile et produire trois tables métier.',
};

const acid = {
  id: 'acid_postgres',
  title: 'Les transactions ACID dans PostgreSQL',
  label: 'Rappel SQL · Bases relationnelles',
  objective: 'Valider ou annuler un transfert de stock, puis observer le résultat depuis deux sessions.',
  quizTitle: 'ACID et PostgreSQL',
  quizLabel: 'QCM SQL',
};

const joins = {
  id: 'jointures_sql',
  title: 'Les jointures en SQL',
  label: 'Rappel SQL · Bases relationnelles',
  objective: 'Relier des articles à leurs catégories et choisir les lignes à conserver.',
};

const degreesOfFreedom = {
  id: 'degres_liberte_pandas',
  title: 'pandas · Degrés de liberté et écart-type',
  label: 'Rappel statistique',
  objective: 'Choisir le diviseur de la variance et calculer un écart-type par produit.',
  section: 'statistics',
  recapSlides: 2,
};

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
    introductionSlides: 4,
    maxTheorySlides: 1,
    recapSlides: 4,
    next: { title: 'Revenir aux supports préparatoires', href: 'index.html#supports-preparatoires' },
  },
  {
    id: 'ventes_postgres',
    title: 'pandas et PostgreSQL · Du registre de ventes au data mart',
    quizTitle: 'pandas et PostgreSQL',
    label: 'Support préparatoire',
    objective: 'Charger six ventes dans PostgreSQL et construire des indicateurs par produit.',
    introductionSlides: 1,
    recapSlides: 2,
    next: { title: 'Passer au support ETL et ELT', href: 'etl_elt.html' },
  },
  {
    id: 'etl_elt',
    title: 'ETL et ELT · Repérer les étapes d’un pipeline',
    quizTitle: 'ETL et ELT',
    label: 'Support préparatoire',
    objective: 'Identifier où les données sont chargées et transformées dans un pipeline.',
    next: { title: 'Passer au schéma en étoile', href: 'schema_etoile.html' },
  },
  {
    id: 'schema_etoile',
    title: 'Schéma en étoile · Analyser les ventes',
    quizTitle: 'Schéma en étoile',
    label: 'Support préparatoire',
    objective: 'Relier les ventes aux produits, aux dates et aux magasins pour analyser le chiffre d’affaires.',
    maxTheorySlides: 3,
    recapSlides: 2,
    next: { title: 'Faire le QCM sur le schéma en étoile', href: 'qcm_schema_etoile.html' },
  },
];

const chapters = [
  {
    id: '01_besoin_metier',
    title: 'Le besoin métier',
    label: 'Cas pratique · Transport et logistique',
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
  {
    id: '04_delivery_elt',
    title: 'Du registre au bilan du matin',
    quizTitle: 'Le bilan des tournées',
    label: 'Cas pratique · Pipeline des livraisons',
    objective: 'Construire et tester un bilan par tournée en 12 exercices, de pandas à l’ELT dans DuckDB.',
  },
];

function escapeHtml(text) {
  return text.replace(/[&<>"']/g, character => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;',
  })[character]);
}

function includeExercises(markdown) {
  const links = /^\[Énoncé de l’exercice\]\(\.\.\/\.\.\/sandbox\/([a-z0-9_/-]+)\/README\.md\)$/gm;
  return markdown.replace(links, (_, directory) => {
    const folder = path.join(sandbox, directory);
    return fs.readFileSync(path.join(folder, 'README.md'), 'utf8')
      .replace(/^#{1,2} [^\n]+\n+/, '')
      .replace(/^\[Script Python\]\(([a-z0-9_]+\.py)\)$/gm, (_, filename) => {
        const code = fs.readFileSync(path.join(folder, filename), 'utf8').trimEnd();
        return `\`\`\`python\n${code}\n\`\`\``;
      })
      .trim();
  });
}

const isExerciseTitle = title => /^Exercice\b/.test(title);
const isQuizTitle = title => /^QCM\b/.test(title);

function checkChapterRhythm(titles, source, { introductionSlides = 0, maxTheorySlides = 2, quizTitle }, kind) {
  const questionCount = titles.filter(isQuizTitle).length;
  const minimumQuestions = 15;
  if (questionCount > 0 && questionCount < minimumQuestions) {
    throw new Error(`Le QCM de ${source} doit comporter au moins ${minimumQuestions} questions.`);
  }
  if (kind === 'quiz') {
    if (!titles.every(isQuizTitle)) throw new Error(`Seules les questions du QCM sont attendues dans ${source}.`);
    return;
  }

  if (kind === 'introduction') {
    if (titles.length !== introductionSlides || titles.some(title => /^(Exercice|QCM)\b/.test(title))) {
      throw new Error(`${introductionSlides} cartes de présentation sont attendues dans ${source}.`);
    }
    return;
  }

  const introduction = titles.slice(0, introductionSlides);
  const lessons = titles.slice(introductionSlides);
  const firstQuiz = lessons.findIndex(isQuizTitle);
  const hasQuiz = firstQuiz >= 0;
  const practice = hasQuiz ? lessons.slice(0, firstQuiz) : lessons;
  if (introduction.some(title => /^(Exercice|QCM)\b/.test(title)) ||
      hasQuiz !== (kind === 'chapter' && !quizTitle) ||
      !isExerciseTitle(practice.at(-1) ?? '') ||
      (hasQuiz && !lessons.slice(firstQuiz).every(isQuizTitle))) {
    throw new Error(`Vérifiez la place des exercices et des QCM dans ${source}.`);
  }

  let theorySlides = 0;
  for (const title of practice) {
    theorySlides = isExerciseTitle(title) ? 0 : theorySlides + 1;
    if (theorySlides > maxTheorySlides) {
      throw new Error(`Au plus ${maxTheorySlides} carte(s) de théorie avant chaque exercice dans ${source}.`);
    }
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
  const isQuiz = kind === 'quiz';
  const section = chapter.section ?? kind;
  const sectionLink = sectionLinks[section];
  const isPreparatory = section === 'preparatory';
  const theme = isPreparatory ? ` data-prep-theme="${chapter.theme ?? chapter.id}"` : '';
  const itemLabel = isQuiz ? 'Question' : 'Slide';
  const itemsLabel = isQuiz ? 'questions' : 'slides';
  const title = escapeHtml(chapter.title);
  const label = escapeHtml(chapter.label);
  const nextTitle = nextChapter ? escapeHtml(nextChapter.title) : 'Revenir au cours';
  const nextLink = nextChapter?.href ?? (nextChapter ? `${nextChapter.id}.html` : 'index.html');

  const outline = titles.map((slideTitle, index) => {
    const number = index + 1;
    const active = index === 0 ? ' aria-current="step"' : '';
    return `              <a class="slide-link" href="#slide-${number}" data-slide-link="${number}"${active}><small>${String(number).padStart(2, '0')}</small><span>${slideTitle}</span></a>`;
  }).join('\n');

  const slides = sections.map((section, index) => {
    const number = index + 1;
    const exercise = isExerciseTitle(titles[index]);
    const question = isQuizTitle(titles[index]);
    const theory = !exercise && !question && kind !== 'introduction';
    const recap = theory && index < (chapter.recapSlides ?? 0);
    const cardType = exercise ? ' exercise' : question ? ' qcm' : theory ? ' theory' : '';
    const cardLabel = exercise ? 'Exercice' : recap ? 'Rappel' : theory ? 'Cours' : label;
    const content = section
      .replace(/\b(href|src)="([^"]+)"/g, (attribute, name, url) => {
        if (/^(?:[a-z][a-z\d+.-]*:|[\/#])/i.test(url)) return attribute;
        return `${name}="${path.posix.join(path.posix.dirname(source), url)}"`;
      })
      .replace(/<pre>/g, '<pre tabindex="0">')
      .replace(/<table>/g, '<div class="table-wrap" tabindex="0"><table>')
      .replace(/<\/table>/g, '</table></div>');
    const body = question ? renderQuiz(content, number) : `            <div class="prose">
${content.trim()}
            </div>`;
    const nextAction = number === count ? `
            <div class="chapter-end"><a class="button primary" href="${nextLink}">${nextTitle} →</a></div>` : '';
    return `          <article class="slide-card${cardType}" id="slide-${number}" aria-labelledby="slide-label-${number}"${index > 0 ? ' hidden' : ''}>
            <p class="question-kicker" id="slide-label-${number}">${cardLabel} <span class="pill">${number} / ${count}</span></p>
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
      <a class="back-link" href="${sectionLink.href}">${sectionLink.title}</a>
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

function renderSeparateQuiz(chapter, section) {
  renderChapter({
    id: `qcm_${chapter.id}`,
    title: `QCM · ${chapter.quizTitle}`,
    label: chapter.quizLabel ?? (section === 'preparatory' ? 'QCM préparatoire' : 'QCM du cas pratique'),
    objective: 'Cliquez sur une réponse pour lire l’explication et suivre votre score.',
    section,
    theme: chapter.id,
  }, { title: 'Revenir au support', href: `${chapter.id}.html` }, 'quiz');
}

renderChapter(introduction, { title: 'Ouvrir les supports préparatoires', href: sectionLinks.preparatory.href }, 'introduction');

preparatory.forEach(chapter => {
  renderChapter(chapter, chapter.next, 'preparatory');
  renderSeparateQuiz(chapter, 'preparatory');
});

const project = { title: 'Ouvrir le TP de synthèse', href: 'tp_geneve.html' };
chapters.forEach((chapter, index) => {
  renderChapter(chapter, chapters[index + 1] ?? project);
  if (chapter.quizTitle) renderSeparateQuiz(chapter, 'chapter');
});
renderChapter(tpGeneve, { title: 'Revenir au cours', href: sectionLinks.tp.href }, 'tp');

renderChapter(acid, { title: 'Faire le QCM ACID', href: 'qcm_acid_postgres.html' }, 'reminder');
renderSeparateQuiz(acid, 'reminder');
renderChapter(joins, { title: 'Pratiquer les jointures avec DuckDB', href: 'duckdb.html#que-devient-un-produit-inconnu' }, 'reminder');
renderChapter(degreesOfFreedom, { title: 'Continuer avec le Z-score', href: 'ventes_postgres.html#lire-un-z-score' }, 'reminder');
