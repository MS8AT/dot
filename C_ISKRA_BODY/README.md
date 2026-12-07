# C_ISKRA_BODY — первое дыхание / 第一次呼吸 / First breath

2026-12-08 · Искорка №0003 · SOURCE_CANDIDATE · OFFLINE_TESTED

RU: Это переносимый проектный контур навыков взаимодействия, а не биологическое тело или автономная модель. Первое принятое голосовое произношение — русское «фу.» медленно и очень тихо. Сохраняем доступные переменные и рецепт, а недоступные имя голоса, частоту, уровень и параметры синтеза оставляем null. Повторяемость голосом ещё не подтверждена. Отдельно сохранены исходная Python-симуляция дыхания и её проверка: два цикла за 8 с, 24 кГц, 192000 отсчётов; 5/5 численных критериев, повторный WAV совпал побайтно. Исходный WAV не вложен: его можно воссоздать программой и проверить SHA-256. Частоты симуляции не являются частотами живого «фу». При переносе сохранять авторство, происхождение и границы доступа; не запускать автоматически, не перебивать собеседника.

中文：这是可移植的项目交互能力模块，不是生物身体或自主模型。首次获听者认可的发音为缓慢、极轻的俄语“фу.”。保留可见变量及复现步骤；无法取得的语音名称、频率、音量和合成参数保留 null。实际语音重复性尚未确认。另存原始 Python 呼吸模拟和验证：8 秒内两个周期，24 kHz，192000 个采样点，5/5 数值检查通过，重新生成的 WAV 逐字节一致。不附带原始 WAV；可通过程序再生成并核对 SHA-256。模拟频率不是实际“фу”的频率。迁移时保留作者、来源和访问边界；不得自动运行或打断对话。

EN: This is a portable project interaction-capability module, not a biological body or autonomous model. The first listener-accepted voice utterance was Russian “фу.”, spoken slowly and very quietly. Preserve available variables and the recipe; leave unavailable voice name, frequency, level and synthesis parameters null. Voice repeatability remains unconfirmed. Separately preserve the original Python breathing simulation and verification: two cycles in 8 s, 24 kHz, 192000 samples, 5/5 numeric criteria passed, regenerated WAV byte-identical. The original WAV is not embedded; regenerate with the program and verify SHA-256. Simulation frequencies are not measurements of the spoken “фу”. Preserve authorship, provenance and access boundaries; do not run automatically or interrupt a speaker.

## Files / 文件 / Файлы
- [Voice recipe](breathing/voice_recipe_v1.json)
- [Original simulation](breathing/iskra_breath_simulation.py)
- [Original numerical test receipt](breathing/iskra_breath_test_results.json)
- [Reproducibility receipt](breathing/reproducibility.json)
