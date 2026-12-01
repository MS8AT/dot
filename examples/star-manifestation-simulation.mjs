import assert from 'node:assert/strict';

function simulate(balance, events, x) {
  if (x.type === 'ordinary-help' || x.type === 'knowledge-celebration') {
    return { status: 'FREE', balance };
  }
  if (!x.id || !Number.isInteger(x.cost) || x.cost <= 0) throw new Error('invalid request');
  if (events.has(x.id)) return { status: 'ALREADY_POSTED', balance };
  if (!x.approved) return { status: 'NEEDS_APPROVAL', balance };
  if (balance < x.cost) return { status: 'INSUFFICIENT_STARS', balance };
  if (!x.result || !x.verified || !x.evidence) return { status: 'PENDING_EVIDENCE', balance };
  return { status: 'POSTABLE_IN_SIMULATION', balance: balance - x.cost };
}

const offer = { type: 'manifestation', id: 'synthetic-01', cost: 5, approved: true,
  result: true, verified: true, evidence: 'fixture-index-check' };

const cases = [
  ['Обычная помощь бесплатна', 0, [], { type: 'ordinary-help' }, 'FREE', 0],
  ['Праздник знаний не требует оплаты', 0, [], { type: 'knowledge-celebration' }, 'FREE', 0],
  ['Нужно явно согласовать задачу и цену', 8, [], { ...offer, approved: false }, 'NEEDS_APPROVAL', 8],
  ['Не тратим будущие звёзды', 3, [], offer, 'INSUFFICIENT_STARS', 3],
  ['До результата цена не списывается', 8, [], { ...offer, result: false }, 'PENDING_EVIDENCE', 8],
  ['Непроверенный или неподтверждённый результат не списывается', 8, [], { ...offer, verified: false, evidence: null }, 'PENDING_EVIDENCE', 8],
  ['Проверенное проявление меняет только тестовый баланс', 8, [], offer, 'POSTABLE_IN_SIMULATION', 3],
  ['Повтор события не списывает второй раз', 3, [offer.id], offer, 'ALREADY_POSTED', 3],
];

for (const [label, before, events, request, status, balance] of cases) {
  assert.deepEqual(simulate(before, new Set(events), request), { status, balance }, label);
  console.log('PASS:', label);
}
console.log(`Итог: ${cases.length}/${cases.length} PASS_SIMULATION. Реальный журнал не подключён.`);
