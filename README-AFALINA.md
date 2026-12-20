# stressapptest: gear-репозиторий для AltLinux (p11)

Пакет `stressapptest`: нагрузочный тест памяти, кешей процессора, дисков и сети (Google). Проверка серверов и запчастей перед вводом в работу. Пример: `stressapptest -s 3600 -M 90%` (час, 90% памяти); `-W` больше нагрузка на ЦП, `-f /mnt/x/file1 -f /mnt/x/file2` ещё и диски.

Upstream: https://github.com/stressapptest/stressapptest, лицензия Apache-2.0. Зеркало на GitHub: `antioff/stressapptest` (публичный).

## Как устроен репозиторий

Это клон git upstream (remote `upstream`). Ветка `afalina` начинается с
тега upstream и добавляет только наши файлы:

| Путь | Что это |
|---|---|
| `.gear/rules` | правило `tar: v@version@:.`: архив дерева upstream по тегу |
| `.gear/stressapptest.spec` | spec, подробности в комментариях |
| `.gear/tags/` | список тегов upstream для gear (`gear-store-tags -a`) |
| `update-sources.sh` | обновление до нового тега upstream |
| `README-AFALINA.md` | этот файл |

## Сборка и выкладка

```bash
~/aflinux/git/RPM/build-gear.sh stressapptest
```

Собирает закоммиченное состояние в hasher `~/hasher_p11`, кладёт rpm в
`~/aflinux/repo/x86_64/RPMS.aflinux`, src.rpm в `~/aflinux/repo/srpm`,
пересобирает индексы и пушит ветки и теги на GitHub. Проба без коммита:
`COMMIT=1 ~/aflinux/git/RPM/build-gear.sh stressapptest`.

## Обновление

Автоматически:

```bash
cd ~/aflinux/git/RPM/stressapptest
./update-sources.sh        # только слить новый тег, поправить spec, тег gear
./update-sources.sh -c     # то же и сразу сборка с выкладкой
```

Скрипт (общий `../update-upstream-git.sh`) берёт теги из remote
`upstream`, находит новейший тег `v<версия>`, сливает его в
`afalina`, ставит `Version`, `Release: alt1`, запись changelog,
обновляет `.gear/tags`, делает коммит и тег `<Version>-<Release>`.

Вручную:

```bash
git fetch --tags upstream
git merge --no-ff vНОВАЯ_ВЕРСИЯ
# в .gear/stressapptest.spec: Version, Release: alt1
add_changelog -e "- New version НОВАЯ_ВЕРСИЯ." .gear/stressapptest.spec
gear-store-tags -a
git add -A && gear-commit --no-edit && gear-create-tag
~/aflinux/git/RPM/build-gear.sh stressapptest
```

Правка только упаковки (spec) при той же версии: `Release` +1
(alt2, alt3 ...), `add_changelog`, коммит, `gear-create-tag`, сборка.

## Что встроено и почему

Ничего: программа без сторонних библиотек, из системы берёт glibc, libstdc++ и libaio.

Правило: всегда системные библиотеки p11 вместо встроенных копий, где
можно; проверять при каждом обновлении пакета или ветки ALT.
