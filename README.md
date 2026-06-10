# QuantAlloc-CO: Motor Cuantitativo de Optimización de Portafolios

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=for-the-badge&logo=mysql&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white)
![Quantitative Finance](https://img.shields.io/badge/Quantitative_Finance-005C84?style=for-the-badge)

Un software modular diseñado para automatizar la ingesta de datos financieros, estructurar bases de datos relacionales y optimizar la asignación estratégica de activos (SAA) en el mercado colombiano e internacional, utilizando teoría de portafolios moderna y técnicas de Data Science.

---

## 💡 El Porqué: Propósito del Proyecto

El sector financiero a menudo presenta una brecha profunda entre los modelos teóricos aprendidos en la academia y la infraestructura de datos que exige la práctica corporativa. Este proyecto nace con un objetivo fundamental: **construir una herramienta técnica para la toma de decisiones**, alejándose de los simples ejercicios académicos aislados.

La finalidad es crear un sistema de extremo a extremo que un gestor de portafolios, un comité de inversiones o un socio de negocio podría auditar y utilizar para respaldar sus decisiones de asignación de capital con rigor matemático e infraestructura de datos automatizada.

## 🚀 El Producto Mínimo Viable (MVP)

En su versión inicial (MVP), QuantAlloc-CO funciona como un motor automatizado que logra:
1. **Parametrización:** Recibir un perfil de riesgo (Conservador, Moderado, Agresivo) y traducirlo en restricciones matemáticas de SAA.
2. **Ingesta:** Conectarse vía API para descargar el histórico de precios de activos seleccionados (renta fija y variable).
3. **Persistencia:** Almacenar de manera segura las series de tiempo en una base de datos relacional.
4. **Optimización:** Consultar los datos, calcular la matriz de varianzas-covarianzas y ejecutar la optimización de Markowitz para entregar los pesos exactos de inversión ($W_i$) que maximizan el Ratio de Sharpe.

## 🌟 ¿Qué lo hace diferente?

A diferencia de los repositorios estándar de *Data Science* que operan sobre bases de datos estáticas (archivos CSV pre-limpiados) de forma local, QuantAlloc-CO destaca por:
* **Enfoque de Mercado Local y Global:** Incorpora instrumentos reales del entorno colombiano (como el comportamiento de los TES en la BVC y la TRM) integrados con activos globales, reflejando el verdadero desafío de un inversionista en la región.
* **Diseño Orientado a Sistemas:** Aplica una arquitectura de *software* real, dividiendo el problema en módulos independientes para garantizar escalabilidad.

## ⚙️ Justificación de la Pila Tecnológica (Stack)

Cada herramienta fue seleccionada bajo un criterio de eficiencia y estándar de la industria:
* **Python (SciPy, Pandas, NumPy):** Elegido por ser el estándar indiscutible en finanzas cuantitativas. Permite unificar la lógica del *backend* con cálculos estadísticos complejos.
* **APIs Financieras:** Su uso garantiza que la herramienta se alimente de las condiciones vivas del mercado. Un modelo de toma de decisiones no puede depender de archivos estáticos desactualizados.
* **SQL (MySQL):** Implementado para garantizar la persistencia e integridad de los datos. En un entorno corporativo, optimizar las consultas y evitar llamadas redundantes a servicios externos es vital. Usar SQL demuestra comprensión de la arquitectura de datos empresariales.

---

## 🏗️ Arquitectura del Sistema y Fases de Desarrollo

El desarrollo de este software está estructurado de forma secuencial en tres fases lógicas. Esta modularidad garantiza que la extracción de datos sea independiente del cálculo matemático, asegurando la robustez del sistema.

### 🚧 Fase 1: Infraestructura y Bases de Datos (El Cimiento)
El desarrollo de cualquier modelo cuantitativo robusto comienza por garantizar la integridad, persistencia y disponibilidad de la información. Esta fase se centra en la ingeniería de datos pura. Al conectar el sistema a APIs financieras para capturar el comportamiento de instrumentos (como los TES y activos de la BVC) y almacenarlos en un esquema relacional estructurado en MySQL, se elimina la dependencia de archivos planos estáticos. Esta decisión arquitectónica simula un entorno de producción real: el motor matemático consumirá series de tiempo limpias y actualizadas directamente mediante consultas SQL, minimizando la latencia, evitando llamadas redundantes a servidores externos y previniendo errores de formato.

### ⚙️ Fase 2: Motor de Optimización y Reglas de Negocio (El Cerebro)
La separación de esta fase responde a un principio estricto de arquitectura modular: la lógica matemática debe operar de manera independiente a la tubería de extracción de datos. En esta etapa se procesan las matrices de covarianza y los retornos esperados utilizando solucionadores numéricos en Python. El núcleo es la implementación del algoritmo de optimización para trazar la frontera eficiente, pero condicionado a las reglas paramétricas de la Asignación Estratégica de Activos (SAA). Esto asegura que la optimización no sea un simple cálculo matemático ciego, sino un modelo que respeta estrictamente los topes de riesgo y las restricciones operativas del perfil del inversionista.

### 📊 Fase 3: Salidas, Métricas y Escalabilidad (El Entregable)
Un modelo financiero carece de valor de negocio si sus resultados no son interpretables por un comité de inversiones o un cliente final. Esta fase final traduce la complejidad del arreglo de pesos ($W_i$) en métricas corporativas estándar y procesables: Ratio de Sharpe, volatilidad esperada del portafolio y análisis de sensibilidad macroeconómica. Al consolidar esta capa de presentación de forma independiente, el *software* queda preparado para escalar. Sienta las bases para futuras iteraciones del proyecto, permitiendo conectar los resultados a *dashboards* interactivos o integrar canalizaciones de Machine Learning para proyectar regímenes de riesgo sin tener que reescribir el código base.
### Mapa de Arquitectura Lógica

```mermaid
graph TD
    classDef fase1 fill:#e1f5fe,stroke:#0288d1,stroke-width:2px,color:#000
    classDef fase2 fill:#e8f5e9,stroke:#388e3c,stroke-width:2px,color:#000
    classDef fase3 fill:#fff3e0,stroke:#f57c00,stroke-width:2px,color:#000
    classDef db fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px,color:#000

    subgraph Fase_1 [FASE 1: Infraestructura y Datos]
        A[Módulo 1: Entradas\nPerfil de Riesgo y SAA]:::fase1
        B[Módulo 2: Ingesta de Datos\nAPIs: BVC, TES, TRM, Global]:::fase1
        C[(Base de Datos MySQL\nHistóricos Limpios)]:::db
        
        B -- "Limpieza y Transformación" --> C
    end

    subgraph Fase_2 [FASE 2: Motor Matemático]
        D{Módulo 3: Optimización\nMotor Markowitz / SciPy}:::fase2
        
        A -- "Restricciones y Límites\nEj. Max Renta Variable 30%" --> D
        C -- "Consulta SQL SELECT\nMatrices de Precios" --> D
    end

    subgraph Fase_3 [FASE 3: Salidas y Entregables]
        E[Módulo 4: Reportes y Métricas]:::fase3
        F[Distribución de Pesos Óptimos]:::fase3
        G[Métricas: Sharpe, Volatilidad, VaR]:::fase3
        
        D -- "Resultados del Algoritmo" --> E
        E --> F
        E --> G
    end

