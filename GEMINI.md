# GEMINI.md — Project Context

## Stack
- **Frontend:** Cliente oficial de Lineage II Essence (Protocolo 563 — *Celestial Destiny*, sin modificaciones ni distribución de cliente; server-side only).
- **Backend:** Java 25 (`-source 25 -target 25`, `UTF-8`) bajo `org.l2jmobius.*` (`GameServer`, `LoginServer`, `Dashboard`, `DatabaseInstaller`), con MariaDB/MySQL (`mysql-connector-j-9.5.0.jar`, `HikariCP-7.0.2.jar`, `slf4j-api-2.0.17.jar`).
- **Estado / IPC:** Estado en memoria del `GameServer` con persistencia SQL vía HikariCP; comunicación Cliente–Servidor mediante paquetes binarios Little Endian (`GamePacketHandler`, `ClientPackets`, `ExClientPackets`, `ServerPacket`).
- **Estilos:** Datapack XML validado contra esquemas XSD (`dist/game/data/xsd/`), configuraciones `.ini`/`.xml` (`dist/game/config/`, `dist/login/config/`) y UI de consola/Dashboard (`Dashboard.jar`).
- **Lint / Formateo:** Eclipse JDT / Java Language Server (`.project`, `.classpath`) + validación estructural XSD para los XMLs del datapack.
- **Testing:** Verificación de compilación con Apache Ant (`build.xml`) y arranque en runtime revisando `dist/game/log/error0.log`, `dist/game/log/java0.log` y `dist/login/log/`.

## Arquitectura
- **Contexto Pesado Local:** `build/bin/`, `bin/`, `dist/game/log/`, `dist/login/log/`, `dist/game/cachedir/`, `log/`, geodata (`dist/game/data/geodata/`), JARs compilados (`dist/libs/*.jar`) y archivos `.class`. No indexar.
- **Estructura de Monorepo/Workspace:**
  - `java/`: Código fuente principal (`org/l2jmobius/{commons,gameserver,loginserver,log,tools}`).
  - `dist/`: Distribución y datapack del servidor (`game/`, `login/`, `libs/`, `db_installer/`, `images/`, `backup/`).
  - `dist/game/data/scripts/`: Scripts Java dinámicos (`ai/`, `custom/`, `events/`, `handlers/`, `instances/`, `quests/`, `village_master/`).
  - `launcher/` y raíz (`build.xml`, `build.sh`, `build.vbs`): Perfiles de lanzamiento de Eclipse (`Gameserver.launch`, `Loginserver.launch`, `Search.launch`) y scripts de compilación.
- **Decisiones clave:**
  - Compilación unificada con Apache Ant (`build.xml`) hacia `build/bin/` y empaquetado de `GameServer.jar`, `LoginServer.jar`, `Dashboard.jar` y `DatabaseInstaller.jar` en `dist/libs/` y `dist/db_installer/`.
  - Acoplamiento estricto Java–XML: los XMLs en `dist/game/data/stats/` dependen literalmente de los Enums (`WeaponType`, `TraitType`, `BodyPart`, etc.) y handlers en `dist/game/data/scripts/handlers/effecthandlers/`.

## Convenciones
- **Lenguaje:** Java 25 estricto (`source="25"`, `target="25"`, `encoding="UTF-8"`). Verificar siempre en `java/` y `dist/game/data/scripts/` la existencia real de clases, métodos y Enums bajo `org.l2jmobius.*` (sin extrapolar APIs de otras ramas).
- **Imports:** Jerarquía `org.l2jmobius.*` y librerías declaradas en `.classpath` / `dist/libs/`.
- **Formato / Lint:** Codificación `UTF-8` obligatoria en `.java` y `.xml`; contrastar atributos y tags XML contra `dist/game/data/xsd/`.
- **Generación de Código:** Archivos compilados y empaquetados (`build/`, `bin/`, `dist/libs/{GameServer,LoginServer,Dashboard}.jar`, `dist/db_installer/DatabaseInstaller.jar`) NO deben editarse manualmente. Regenerar vía `ant` (`build.xml`).

## Comandos
- **Install:** `.\build.vbs` (Windows) o `./build.sh` (Linux/macOS) — descarga JDK 25 y Apache Ant automáticamente si no están presentes.
- **Dev:** Lanzar desde Eclipse/VS Code mediante `launcher/Loginserver.launch` y `launcher/Gameserver.launch`, o ejecutar `dist/login/LoginServer.vbs` (`.sh`) y `dist/game/GameServer.vbs` (`.sh`).
- **Build:** `ant compile` (compila a `build/bin/`), `ant gameserver` / `ant loginserver` (actualiza `dist/libs/*.jar`), o `ant` (target por defecto `cleanup`: genera `build/L2J_Mobius_Essence_10.3_CelestialDestiny.zip`).
- **Test:** Compilación limpia (`ant compile`) + arranque del servidor verificando 0 excepciones en `dist/game/log/error0.log` y `dist/game/log/java0.log`.
- **Lint / Typecheck:** `ant checkRequirements compile` y validación de esquemas XSD en `dist/game/data/xsd/`.
- **Fix & Doc:** `ant compile && python scribe.py "{{file}}" "fix" "green"`

## 3. Operaciones del Executor (`ollama-bridge` MCP)
> ⚠️ REGLA: El Planner NO usa comandos shell directamente para compilar o editar código del proyecto; delega al Executor vía `ollama-bridge`.

- **`ollama_search`:** Buscar texto, símbolos o definiciones dentro del workspace ignorando binarios y carpetas generadas.
- **`ollama_read_file`:** Leer archivos o rangos específicos (`start_line` / `end_line`).
- **`ollama_create_file`:** Crear archivos nuevos dentro del workspace usando Ollama.
- **`ollama_edit_file`:** Aplicar cambios atómicos en archivos existentes (preferir `start_line` / `end_line` en archivos grandes).
- **`ollama_run_command`:** Ejecutar comandos de compilación/validación en el workspace (con `summarize_output: true` para logs largos).
- **`summarize` / `ollama_generate` / `ollama_chat` / `ollama_list_models`:** Pre-filtrado local de logs, generación e inspección de modelos en Ollama.
- **Documentación en Vault (Planner):** Gemini registra el cierre en `D:\App-Pensadero\Pensadero\Pensadero\L2_Essence_Dev` (`_Log/`, `03_Bugs_Activos/`, `04_Soluciones_Resolve/`).

## 4. Comandos de Referencia (Solo para `ollama_run_command`)
> Estos comandos son parámetros internos para la herramienta `ollama_run_command` del Executor.

- **Test Suite:** `ant compile`
- **Lint:** `ant checkRequirements compile`
- **Build:** `ant gameserver`

## Restricciones
- **No datos sensibles/privados en commits:** Prohibido incluir credenciales de BD (`dist/game/config/Database.ini`, `dist/login/config/Database.ini`), `hexid.txt`, dumps de DB, logs (`dist/*/log/`, `log/`), arte privativo o código de cliente desensamblado. Mantener binarios y cachés en `.gitignore`.
- **Abstracción de Entornos:** No hardcodear rutas locales absolutas ni modificar archivos del cliente oficial; mantener todo el desarrollo 100% server-side bajo `org.l2jmobius.*`.
- **Referencias Internas:** Toda referencia en XMLs (`weapon_type`, `bodypart`, `effect name`) debe corresponder exactamente a Enums y handlers existentes en el código fuente Java (`WeaponType`, `TraitType`, `handlers/effecthandlers/`), nunca strings inventados.
- **Tests sin Dumps:** Las validaciones locales no deben depender de dumps productivos ni dejar conexiones abiertas en HikariCP; operaciones masivas en BD deben ejecutarse dentro de transacciones explícitas (`setAutoCommit(false)` / `commit()` / `rollback()`).
- **No editar archivos autogenerados:** No modificar manualmente `.class`, `bin/`, `build/` ni los `.jar` en `dist/libs/` o `dist/db_installer/`; regenerar siempre mediante `build.xml`.
