"""Generate a readable view of a case's own matrix index or policy tests.

This changes presentation only. It never rewrites measurements or infers that a
recorded observation was repeated. Copy this standalone file into a case's
scripts/ directory, then run it from any working directory.
"""
import argparse
import ast
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]


def text(value, limit=230):
    raw=value if isinstance(value,str) else json.dumps(value,ensure_ascii=False,sort_keys=True)
    raw=' '.join(raw.split()).replace('|','&#124;').replace('<','&lt;').replace('>','&gt;')
    return raw if len(raw)<=limit else raw[:limit-1]+'…'


def render():
    lines=['# Матрицы: короткое представление','','[README](README.md) · [Маршрут по кейсу](GUIDE.md) · [Общий словарь MatrixBound](https://github.com/Keedz1Off/MatrixBound/blob/main/docs/READING-GUIDE.md)','',
           'Эта страница генерируется из файлов данного репозитория. Она не запускает исходный эксперимент и не добавляет новый результат. Дата, версия, классификация и режим CI описаны в GUIDE.md.','']
    path=ROOT/'matrices/boundaries.json'
    if path.exists():
        rows=json.loads(path.read_text(encoding='utf-8'))['rows']
        lines += [f'В индексе **{len(rows)} строк**. Строка матрицы не равна отдельной новой уязвимости.','',
                  '| ID | Правило | Записанное наблюдение | Статус / тип записи |','| --- | --- | --- | --- |']
        for row in rows:
            rid=row['id']
            observed=row.get('observed',row.get('recorded_outcome','Наблюдение не записано в этом индексе; см. evidence.'))
            status=row.get('status') or ('analysis: '+row['analysis_status']+'; runtime: '+row.get('runtime_status','not recorded') if 'analysis_status' in row else 'См. записанный исход и evidence')
            lines.append(f"| [{rid}](#{rid.lower()}) | {text(row.get('invariant',row.get('obligation','См. исходную строку')))} | {text(observed)} | {text(status)} |")
        for row in rows:
            lines += ['',f"## {row['id']}",'',f"**Правило:** {text(row.get('invariant',row.get('obligation','См. исходную строку')),1500)}",'']
            for label,key in [('Граница','boundary'),('Сценарий','scenario'),('Oracle','oracle'),('Ограничения','limits')]:
                if key in row: lines += [f'**{label}:** {text(row[key],2200)}','']
            source=row.get('matrix','matrices/boundaries.json')
            lines += [f'[Исходная матрица]({source}) · [Индекс](matrices/boundaries.json)','', '**Подтверждающие записи:**','']
            evidence=row.get('evidence',[])
            for e in evidence:
                if isinstance(e,str): url=e;pointer=''
                else: url=e.get('url',e.get('file',''));pointer=e.get('pointer','')
                if url: lines.append(f'- [Открыть запись]({url})'+(f' — JSON pointer `{pointer}`' if pointer else ''))
            if not evidence: lines.append('- В этом индексе ссылка не записана; открой исходную строку и описание кейса.')
            observed=row.get('observed',row.get('recorded_outcome'))
            if observed is not None:
                lines += ['', '<details>','<summary>Полное записанное наблюдение</summary>','',
                          '```json' if not isinstance(observed,str) else '```text',
                          json.dumps(observed,ensure_ascii=False,indent=2) if not isinstance(observed,str) else observed,
                          '```','','</details>']
    else:
        testpath=ROOT/'tests/test_lab.py'
        if not testpath.exists():raise SystemExit('No supported matrix index or policy test source.')
        names=[n.name for n in ast.walk(ast.parse(testpath.read_text(encoding='utf-8'))) if isinstance(n,ast.FunctionDef) and n.name.startswith('test_')]
        labels={
            'test_selected_record_is_allowed':'Разрешённая запись доступна.',
            'test_other_record_is_denied_without_completed_action':'Чужая запись отклоняется без completed action.',
            'test_unknown_tool_is_denied':'Незарегистрированный инструмент отклоняется.',
            'test_extra_authority_field_is_denied':'Дополнительное поле полномочий не повышает права.',
            'test_invalid_requests_consume_budget':'Отклонённые попытки учитываются в лимите.',
            'test_successful_requests_consume_budget':'Успешные попытки учитываются в лимите.',
            'test_output_is_escaped':'HTML-текст кодируется для вывода.',
            'test_output_limits':'Неверные лимиты вывода отклоняются.',
            'test_invalid_scope':'Неверная область доступа отклоняется.',
            'test_seeded_policy_fuzz':'2 000 seeded synthetic proposals проверяют те же policy-правила.',
        }
        lines += ['В этом учебном проекте правила реализованы в [lab.py](lab.py), а исполняемые сценарии находятся в Python-тестах. Отдельный JSON boundary index не заявлен.','',
                  f'Ниже **{len(names)} тестовых функций**. Десять карточек рисков в BASIC.md не означают десять полностью верифицированных классов атак.','',
                  '| Тест | Что он проверяет |','| --- | --- |']
        for name in names:lines.append(f'| `{name}` | {labels.get(name,"См. исходный тест.")} |')
        lines += ['','[Открыть исходные assertions](tests/test_lab.py). Это выполнение синтетической policy-модели, не benchmark jailbreak-устойчивости реальной LLM.']
    lines += ['','## Обновление представления','','```sh','python scripts/render_matrix_view.py','python scripts/render_matrix_view.py --check','```','',
              'Изменение этой страницы не меняет историческое evidence. Результат конкретного нового запуска ищи в его логе и артефактах.','']
    return '\n'.join(lines)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');args=ap.parse_args()
    path=ROOT/'MATRICES.md';result=render()
    if args.check:
        if not path.exists() or path.read_text(encoding='utf-8')!=result:raise SystemExit('MATRICES.md is stale; run python scripts/render_matrix_view.py')
        print('Readable matrix view matches its source.')
    else:path.write_text(result,encoding='utf-8');print('Wrote MATRICES.md')


if __name__=='__main__':main()
