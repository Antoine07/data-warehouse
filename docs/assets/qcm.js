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

  const form = document.createElement('form');
  form.className = 'qcm-form';
  const fieldset = document.createElement('fieldset');
  const legend = document.createElement('legend');
  legend.append(...question.childNodes);

  const choices = options.map((option, index) => {
    const label = document.createElement('label');
    label.className = 'qcm-choice';
    const radio = document.createElement('input');
    radio.type = 'radio';
    radio.name = 'reponse';
    radio.value = letters[index];
    radio.required = true;
    const text = document.createElement('span');
    text.append(...option.childNodes);
    label.append(radio, text);
    return label;
  });
  fieldset.append(legend, ...choices);

  const button = document.createElement('button');
  button.type = 'submit';
  button.className = 'button primary qcm-check';
  button.textContent = 'Vérifier la réponse';
  form.append(fieldset, button);
  question.replaceWith(form);
  list.remove();

  const result = document.createElement('div');
  result.className = 'qcm-result';
  result.setAttribute('role', 'status');
  result.setAttribute('aria-atomic', 'true');
  const instruction = 'Choisissez une réponse, puis validez-la pour lire l’explication.';
  result.textContent = instruction;
  correction.hidden = true;
  correction.before(result);

  const correctChoice = choices[letters.indexOf(answer)];
  form.addEventListener('submit', event => {
    event.preventDefault();
    const selected = form.querySelector('input:checked');
    if (!selected) return;

    const isCorrect = selected.value === answer;
    correctChoice.classList.add('is-correct');
    selected.closest('label').classList.toggle('is-incorrect', !isCorrect);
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
    panel.scrollIntoView({ block: 'nearest' });
  });

  form.addEventListener('change', () => {
    if (!panel.dataset.result) return;
    delete panel.dataset.result;
    choices.forEach(choice => choice.classList.remove('is-correct', 'is-incorrect'));
    result.textContent = instruction;
  });
});
