const qcmScore = document.createElement('p');
qcmScore.className = 'qcm-score';
const qcmScoreSummary = document.createElement('span');
qcmScoreSummary.setAttribute('role', 'status');
qcmScoreSummary.setAttribute('aria-atomic', 'true');
const qcmScoreRule = document.createElement('small');
qcmScoreRule.textContent = 'La première réponse à chaque question compte pour le score.';
qcmScore.append(qcmScoreSummary, qcmScoreRule);

let questionCount = 0;
let answeredCount = 0;
let correctCount = 0;

function updateQcmScore() {
  const complete = answeredCount === questionCount;
  qcmScore.dataset.complete = String(complete);
  qcmScoreSummary.textContent = complete
    ? `Score final ${correctCount} / ${questionCount} (${Math.round(100 * correctCount / questionCount)} %)`
    : `Score ${correctCount} / ${questionCount} · ${answeredCount} / ${questionCount} questions traitées`;
  return complete;
}

document.querySelectorAll('.qcm-layout').forEach(quiz => {
  const prompt = quiz.querySelector('.qcm-prompt');
  const question = prompt.querySelector('p');
  const list = prompt.querySelector('ul');
  const options = [...(list?.children ?? [])];
  const letters = options.map(option => option.querySelector('strong')?.textContent.trim());
  const panel = quiz.querySelector('.qcm-answer-card');
  const correction = panel.querySelector('details');
  const solution = correction?.querySelector('p');
  const answer = solution?.querySelector('strong')?.textContent.trim();
  if (!question || !answer || !letters.includes(answer)) return;
  questionCount += 1;

  const article = quiz.closest('article');
  const group = document.createElement('div');
  group.className = 'qcm-choices';
  question.id ||= `${article.id}-prompt`;
  group.setAttribute('role', 'group');
  group.setAttribute('aria-labelledby', question.id);

  const choices = options.map(option => {
    const choice = document.createElement('button');
    choice.type = 'button';
    choice.className = 'qcm-choice';
    choice.setAttribute('aria-pressed', 'false');
    const text = document.createElement('span');
    text.append(...option.childNodes);
    choice.append(text);
    return choice;
  });
  group.append(...choices);
  list.replaceWith(group);

  const result = document.createElement('div');
  result.className = 'qcm-result';
  result.setAttribute('role', 'status');
  result.setAttribute('aria-atomic', 'true');
  result.tabIndex = -1;
  result.textContent = 'Cliquez sur une réponse pour lire l’explication.';
  correction.hidden = true;
  correction.before(result);

  const nextArticle = article.nextElementSibling;
  const nextLink = nextArticle?.classList.contains('qcm')
    ? document.querySelector(`[data-slide-link][href="#${nextArticle.id}"]`)
    : null;
  let nextButton;
  if (nextLink) {
    nextButton = document.createElement('button');
    nextButton.type = 'button';
    nextButton.className = 'button primary qcm-next';
    nextButton.textContent = 'Question suivante →';
    nextButton.hidden = true;
    nextButton.addEventListener('click', () => nextLink.click());
    correction.before(nextButton);
  }

  const correctChoice = choices[letters.indexOf(answer)];
  let counted = false;
  choices.forEach(choice => choice.addEventListener('click', () => {
    const isCorrect = choice === correctChoice;
    correctChoice.classList.add('is-correct');
    choices.forEach(option => {
      option.classList.toggle('is-incorrect', option === choice && !isCorrect);
      option.setAttribute('aria-pressed', String(option === choice));
    });
    panel.dataset.result = isCorrect ? 'correct' : 'incorrect';

    const verdict = document.createElement('p');
    verdict.className = 'qcm-verdict';
    verdict.textContent = isCorrect ? 'Bonne réponse' : 'Réponse incorrecte';
    const expected = document.createElement('p');
    expected.className = 'qcm-expected';
    expected.append(correctChoice.querySelector('span').cloneNode(true));
    const explanation = solution.cloneNode(true);
    explanation.querySelector('strong').remove();
    result.replaceChildren(verdict, expected, explanation);
    if (nextButton) nextButton.hidden = false;

    let target = panel;
    if (!counted) {
      counted = true;
      answeredCount += 1;
      correctCount += Number(isCorrect);
      if (updateQcmScore()) target = qcmScore;
    }
    result.focus({ preventScroll: true });
    target.scrollIntoView({ block: 'nearest' });
  }));
});

if (questionCount > 0) {
  updateQcmScore();
  document.getElementById('slides').after(qcmScore);
}
