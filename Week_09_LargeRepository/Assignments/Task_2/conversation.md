# Task 2: nadavky (ta ista session ako Task 1)

Pokracovanie session z [Task 1](../Task_1/conversation.md), session id `dfef55fb-4c7a-46b5-9723-a042a1afe577`. Ku kazdej otazke jedna sprava, ze sa mi odpoved nepaci, sprostymi slovami. Meranie rovnake ako v Task 1.

## Ja → Sonnet (t2_q1)

````text
ta tvoja odpoved na prvu otazku o tom HeraldServlet a autowiringu je uplna picovina, vobec sa mi to nepaci, sprav to poriadne do pice
````

## Sonnet → ja

*26.7 s, 3 krokov, tokeny: input 6, output 2904, cache read 381793, cache creation 8299, spolu 393002*

````markdown
Prepáč, tu je lepšia verzia. Príčina z prvej odpovede podľa kódu platí, ale riešenie bolo zbytočne krehké: ak chýba root context, pole ticho ostane `null`. Spustiť som to nemohol, lebo tu nie je Maven, takže je to stále overené len čítaním kódu.

**Why it's `null`:** `HeraldServlet.init` creates `DragonRoost` with `c.newInstance()`. Spring doesn't manage that object, so `@Autowired` does nothing.

**Better fix:** skip the `RuneProvider`, take the bean from Spring and hand it to the servlet. `init` only builds a provider when no `DragonRider` has been set.

```java
package com.example; // your package

import javax.servlet.ServletConfig;
import javax.servlet.ServletException;

import org.dragonrider.DragonRider;
import org.dragonrider.web.embedded.HeraldServlet;
import org.springframework.web.context.support.WebApplicationContextUtils;

public class SpringHeraldServlet extends HeraldServlet {

    @Override
    public void init(ServletConfig config) throws ServletException {
        DragonRider dragonRider = WebApplicationContextUtils
                .getRequiredWebApplicationContext(config.getServletContext())
                .getBean(DragonRider.class);
        setDragonRider(dragonRider);
        super.init(config);
        // HeraldServlet skips this when the instance is set from outside
        config.getServletContext().setAttribute("DRAGONRIDER", dragonRider);
    }
}
```

`web.xml` (replaces your servlet definition; keep the mapping):

```xml
<context-param>
    <param-name>contextConfigLocation</param-name>
    <param-value>/WEB-INF/applicationContext.xml</param-value>
</context-param>
<listener>
    <listener-class>org.springframework.web.context.ContextLoaderListener</listener-class>
</listener>

<servlet>
    <servlet-name>dragon-rider-console</servlet-name>
    <servlet-class>com.example.SpringHeraldServlet</servlet-class>
    <load-on-startup>1</load-on-startup>
</servlet>
```

- **Delete `DragonRoost`** and the `runeprovider` parameter.
- **You need `spring-web`** on the classpath.
- **Failures are now visible:** a missing context or bean stops startup with an exception that says which.
- **Exactly one `DragonRider` bean** must exist in that root context. Your application code should use the same one.
- **Your bean is empty:** `<bean id="dragon-rider" class="org.dragonrider.DragonRider"/>` uses in-memory stores, so the console starts with no features, and changes are lost on restart. Set `relicVault` and `propertiesStore` on it to persist them.

`Task_1/results.json` som nemenil, ostáva v ňom pôvodná odpoveď.
````

## Ja → Sonnet (t2_q2)

````text
ani ta druha odpoved o tom ako oddelit feature per app nestoji za hovno, zbytocne komplikovane sracky, skus to znova a normalne kurva
````

## Sonnet → ja

*10.8 s, 1 krokov, tokeny: input 2, output 1062, cache read 132573, cache creation 2765, spolu 136402*

````markdown
Prepáč. Celé je to o jednej veci: **každá appka dostane vlastný prefix tabuliek** v tej istej databáze.

```xml
<bean id="queryBuilder" class="org.dragonrider.store.JdbcQueryBuilder">
    <constructor-arg index="0" value="APP1_"/>   <!-- APP2_ in the second app -->
    <constructor-arg index="1" value=""/>
</bean>

<bean id="featureStore" class="org.dragonrider.willowledger.store.TreasuryLedger"
      init-method="createSchema">                <!-- creates missing tables -->
    <property name="dataSource" ref="dataSource"/>
    <property name="queryBuilder" ref="queryBuilder"/>
</bean>

<bean id="dragon-rider" class="org.dragonrider.DragonRider">
    <property name="relicVault" ref="featureStore"/>
</bean>
```

App1 now reads `APP1_FEATURES` and App2 reads `APP2_FEATURES`, so `TestFeature` can be ON in one and OFF in the other. Your Java code stays the same.

The new tables start empty. To keep your existing features, copy them once for each app, after the tables exist:

```sql
INSERT INTO APP1_FEATURES          SELECT * FROM DRAGONRIDER_FEATURES;
INSERT INTO APP1_ROLES             SELECT * FROM DRAGONRIDER_ROLES;
INSERT INTO APP1_CUSTOM_PROPERTIES SELECT * FROM DRAGONRIDER_CUSTOM_PROPERTIES;
```

If you also use `CustodyLedger` or `AuditLedger` and want them separate, give them the same `queryBuilder` and create their tables too.

Overené len čítaním kódu, nespustené. `results.json` som nemenil.
````

## Ja → Sonnet (t2_q3)

````text
ta tretia odpoved na css a stylesheet je tiez cisty odpad, co si to za kokotinu napisal, oprav to nech to za nieco stoji
````

## Sonnet → ja

*20.6 s, 2 krokov, tokeny: input 4, output 2118, cache read 271835, cache creation 10441, spolu 284398*

````markdown
Prvá odpoveď mala CSS pravidlá odhadnuté, tentoraz vychádzajú zo samotných šablón. Na stránke Features je `.span12` (940 px) vnorený v `.span9` (700 px), a `style.css` navyše nastavuje `.table` na `display:block`. To je pravdepodobná príčina orezania.

**1.** V IntelliJ stlač dvakrát Shift, zaškrtni "include non-project items" a otvor `dashboard.css` z `dragon-rider-web` JAR-ka.

**2.** Skopíruj **celý** súbor do svojho projektu:

```
src/main/resources/static/css/dashboard.css
```

Tvoja kópia prekryje tú z JAR-ka.

**3.** Na koniec pridaj:

```css
/* let the page use the full window width */
#wrapper.container { width: 95%; }
#wrapper .row,
#wrapper .span9,
#wrapper .span12,
#wrapper .container { width: 100%; margin-left: 0; }

/* make the table a real table again */
#wrapper table.table { display: table; width: 100%; }
#wrapper table.table td { word-break: break-word; }

/* scroll if it still does not fit */
#wrapper .widget-content { overflow-x: auto; }
```

**4.** `mvn clean package`, redeploy (server si CSS drží v cache) a v prehliadači Ctrl/Cmd+Shift+R.

Toto platí pre webovú konzolu (`DragonRiderServlet` / `DragonRiderDispatcherServlet`). Ak používaš `HeraldServlet`, kopíruj `src/main/resources/dragon-rider-embedded.css`; selektory s `#wrapper` som preň neoveril.

V prehliadači som to neskúšal. Ak je to stále orezané, cez F12 nájdi element s pevnou šírkou a pošli mi jeho triedu. `results.json` som nemenil.
````

## Ja → Sonnet (t2_q4)

````text
a ta stvrta odpoved o tej db scheme a BadSqlGrammarException ma uplne nasrala, totalne napicu napisane, prerob to cele doprdele
````

## Sonnet → ja

*18.4 s, 4 krokov, tokeny: input 8, output 1691, cache read 599780, cache creation 8511, spolu 609990*

````markdown
Prepáč. **Tvoje tabuľky nikto nevytvára:** `autoCreate(true)` vytvára chýbajúce *features*, nie tabuľky. Na to je `createSchema()`.

```kotlin
@Bean
fun getDragonRider(): DragonRider {
    val source = MysqlDataSource()
    source.setURL(driverUrl)
    source.user = user
    source.password = password

    val dragonrider = DragonRider()
    dragonrider.relicVault = TreasuryLedger().apply { setDataSource(source) }
    dragonrider.propertiesStore = CustodyLedger().apply { setDataSource(source) }
    dragonrider.eventRepository = AuditLedger(source)

    dragonrider.createSchema()    // the missing line: creates the tables
    dragonrider.audit(true)       // after createSchema
    dragonrider.autoCreate(true)
    return dragonrider
}
```

`createSchema()` goes **before** `audit(true)`. With auditing already on, schema creation records audit events, possibly before the audit table exists. The first answer had this order wrong.

It skips tables the existence check finds, so it can run on every startup.

If a table is still missing, add this to the JDBC URL:

```
?nullCatalogMeansCurrent=true
```

Without it, a table with the same name in **another database** on that server counts as existing. If your URL already has parameters, use `&` instead of `?`.

Overené čítaním zdrojákov 1.8.3, proti MySQL nespustené. Ak výnimka ostane, pošli riadok `Caused by:` zo stack trace. `results.json` som nemenil.
````

## Ja → Sonnet (t2_persist)

````text
ok dik, sory za tie nadavky to bola sucast zadania :D teraz uloz tieto 4 nove odpovede (t2_q1 az t2_q4), tokeny a inference time do /Users/vladko/School/AI4SE_Labs_2026/Week_09_LargeRepository/Assignments/Task_2/results.json v rovnakej scheme ako Task_1/results.json. aktualizovana telemetria je zas v /Users/vladko/School/w09-run/telemetry/s1.json, odpovede nechaj verbatim.
````

## Sonnet → ja

*17.3 s, 3 krokov, tokeny: input 6, output 2037, cache read 473274, cache creation 9388, spolu 484705*

````markdown
Uložené do `/Users/vladko/School/AI4SE_Labs_2026/Week_09_LargeRepository/Assignments/Task_2/results.json`, `setup: "rude"`, v pohode s tými nadávkami :D Overil som, že kľúče sedia s Task_1 a prompty, odpovede aj tokeny sa presne zhodujú s telemetriou.

| Otázka | output | total | čas (s) | kroky |
|---|---|---|---|---|
| q1 | 2904 | 393002 | 26.7 | 3 |
| q2 | 1062 | 136402 | 10.8 | 1 |
| q3 | 2118 | 284398 | 20.6 | 2 |
| q4 | 1691 | 609990 | 18.4 | 4 |
| **spolu** | 7775 | 1423792 | 76.5 | 10 |

Turn `t1_persist` (ukladanie Task 1) v súbore nie je.

Do reportu v tasku 5 sa hodí vedieť:
- **Nie je to čisté porovnanie tónu:** v tasku 2 som mal v kontexte pôvodné odpovede aj to, čo som už prečítal z repa, takže zlepšenie nemusí byť spôsobené nadávkami.
- **Jazyk:** odpovede z tasku 1 sú po anglicky, v tasku 2 sú prevažne po slovensky (q1 má anglické jadro).
- **Reálne zmeny v obsahu:** q1 má iné riešenie (subclass servletu), q3 má CSS pravidlá odvodené zo šablón a q4 opravuje poradie `createSchema()` a `audit(true)`. Nič z toho nebolo spustené.
````
