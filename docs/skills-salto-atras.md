# Skills de salto hacia atrás (`DA3` vs `Blink`)

## Regla
Para skills cuyo comportamiento y animación en el cliente es un **salto hacia atrás** (y **no** un teletransporte/blink), usar `<operateType>DA3</operateType>` en lugar de `A1` + `<effect name="Blink">`.

## Por qué
- `A1` + `<effect name="Blink">` (en `dist/game/data/scripts/handlers/skill/effects/Blink.java`) usa por defecto `FlyType.DUMMY` (teletransporte instantáneo) y se ejecuta al final del casteo enviando `ValidateLocation` inmediatamente después de `FlyToLocation`, lo que corta la animación de salto (incluso si se fuerza `WARP_BACK`).
- `DA3` (en `java/org/l2jmobius/gameserver/mechanics/skill/SkillCaster.java`, `handleSkillFly`) envía `FlyType.WARP_BACK` con `animationSpeed = 333` **antes** de `MagicSkillLaunched` y sin `ValidateLocation` inmediato, permitiendo que el cliente ejecute la animación completa de salto hacia atrás.

## Estructura recomendada en XML
- `<operateType>DA3</operateType>`
- `<targetType>TARGET_OR_SELF</targetType>` y `<affectScope>SINGLE</affectScope>` (permite saltar hacia atrás respecto al objetivo o respecto a la dirección actual si no hay objetivo).
- `<castRange>`: define tanto el rango de target como la **distancia del salto hacia atrás** en `DA3`.
- **No** incluir `<condition name="OpBlink">` ni `<effect name="Blink">` (evita doble desplazamiento o bloqueos innecesarios).

## Ejemplos aplicados
- `1145012` (*Ruse*) en `dist/game/data/stats/skills/1145000-1145099.xml`
- `1448` (*Way Back*) en `dist/game/data/stats/skills/01400-01499.xml`
