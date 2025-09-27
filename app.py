
    import io, os, sqlite3, streamlit as st
    st.set_page_config(page_title="Demo: Pruebas en Python (unittest + pytest)", layout="wide")
    st.title("🧪 Demo Didáctica: Pruebas Unitarias e Integración en Python")
    st.caption("unittest + pytest + pytest-cov · SQLite en memoria · Laboratorios interactivos")

    choice = st.sidebar.radio("Secciones", [
        "Introducción","Código de ejemplo (src)","Pruebas unitarias","Pruebas de integración",
        "Laboratorio guiado","Laboratorio interactivo","Desafíos y cobertura (pytest)","Créditos"
    ], index=0)

    project_root = os.path.dirname(__file__)
    src_dir = os.path.join(project_root, "src")
    tests_dir = os.path.join(project_root, "tests")
    tests_py_dir = os.path.join(project_root, "tests_pytest")
    def read_file(p): 
        with open(p,"r",encoding="utf-8") as f: return f.read()

    if choice=="Introducción":
        st.subheader("¿Qué veremos?")
        st.markdown("- unittest (unit + integración)
- pytest (parametrización, estrés)
- pytest-cov (cobertura)
- Laboratorio interactivo con valores editables")
        st.code("Estructura de carpetas:\n- src/\n- tests/ (unittest)\n- tests_pytest/ (pytest)\n- pytest.ini, .coveragerc", language="text")

    elif choice=="Código de ejemplo (src)":
        st.subheader("Módulos de ejemplo")
        file = st.selectbox("Archivo", ["calculator.py","repository.py","service.py"])
        st.code(read_file(os.path.join(src_dir,file)), language="python")

    elif choice=="Pruebas unitarias":
        st.subheader("unittest (unit)")
        st.code(read_file(os.path.join(tests_dir, "test_unit_calculator.py")), language="python")
        if st.button("▶️ Ejecutar pruebas unitarias"):
            import unittest; stream = io.StringIO()
            suite = unittest.defaultTestLoader.loadTestsFromName("tests.test_unit_calculator")
            result = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
            st.text(stream.getvalue()); st.success(f"OK:{result.wasSuccessful()} · Tests:{result.testsRun} · Fallos:{len(result.failures)} · Errores:{len(result.errors)}")

    elif choice=="Pruebas de integración":
        st.subheader("unittest (integración)")
        st.code(read_file(os.path.join(tests_dir, "test_integration_vehicle.py")), language="python")
        if st.button("▶️ Ejecutar pruebas de integración"):
            import unittest; stream = io.StringIO()
            suite = unittest.defaultTestLoader.loadTestsFromName("tests.test_integration_vehicle")
            result = unittest.TextTestRunner(stream=stream, verbosity=2).run(suite)
            st.text(stream.getvalue()); st.success(f"OK:{result.wasSuccessful()} · Tests:{result.testsRun} · Fallos:{len(result.failures)} · Errores:{len(result.errors)}")

    elif choice=="Laboratorio guiado":
        st.subheader("Laboratorio guiado")
        st.markdown("1) Añade casos límite para `mean` y `divide`\n2) Integra más validaciones en `VehicleService`\n3) Crea un test que verifique orden y contenido del inventario")
        with st.expander("Pistas"):
            st.code("def test_divide_negative(self): ...\ndef test_mean_large(self): ...", language="python")

    elif choice=="Laboratorio interactivo":
        st.subheader("Laboratorio interactivo")
        st.markdown("Experimenta con funciones y servicio usando **valores editables**.")
        st.markdown("### A) Calculadora (unit)")
        mode = st.selectbox("Función", ["add","divide","mean","power"], index=0)
        if mode in ("add","divide","power"):
            a = st.number_input("a", value=2.0); b = st.number_input("b", value=3.0)
            if st.button("Calcular", key="calc_btn"):
                from src import calculator as C
                fn = getattr(C, mode)
                try:
                    res = fn(a,b); st.success(f"Resultado: {res}")
                    st.code(f"import unittest\nfrom src.calculator import {mode}\nclass TestAuto(unittest.TestCase):\n    def test_{mode}(self):\n        self.assertEqual({mode}({a}, {b}), {res})", language="python")
                except Exception as e:
                    st.error(f"Excepción: {type(e).__name__}: {e}")
                    st.code(f"import unittest\nfrom src.calculator import {mode}\nclass TestAuto(unittest.TestCase):\n    def test_{mode}_raises(self):\n        with self.assertRaises({type(e).__name__}):\n            {mode}({a}, {b})", language="python")
        else:
            raw = st.text_input("Valores (coma)", value="2,4,6")
            if st.button("Calcular promedio", key="mean_btn"):
                try:
                    data = [float(x.strip()) for x in raw.split(",") if x.strip()]
                    from src.calculator import mean; res = mean(data)
                    st.info(f"Lista: {data}"); st.success(f"Promedio: {res}")
                    expected = "None" if res is None else str(res)
                    st.code(f"import unittest\nfrom src.calculator import mean\nclass TestAuto(unittest.TestCase):\n    def test_mean(self):\n        self.assertEqual(mean({data}), {expected})", language="python")
                except Exception as e: st.error(f"Error: {e}")
        st.divider()
        st.markdown("### B) Inventario (integración)")
        if "lab_conn" not in st.session_state:
            st.session_state.lab_conn = sqlite3.connect(":memory:")
            from src.service import VehicleService
            st.session_state.lab_service = VehicleService(st.session_state.lab_conn)
        brand = st.text_input("Marca", "Toyota"); model = st.text_input("Modelo", "Corolla")
        year = st.number_input("Año", value=2020, step=1, min_value=1800, max_value=3000)
        c1,c2 = st.columns(2)
        with c1:
            if st.button("➕ Registrar", key="add_btn"):
                try:
                    vid = st.session_state.lab_service.register_vehicle(brand, model, int(year))
                    st.success(f"ID: {vid}")
                except Exception as e: st.error(f"Error: {e}")
        with c2:
            if st.button("🔄 Reset DB", key="reset_btn"):
                try: st.session_state.lab_conn.close()
                except Exception: pass
                st.session_state.lab_conn = sqlite3.connect(":memory:")
                from src.service import VehicleService
                st.session_state.lab_service = VehicleService(st.session_state.lab_conn)
                st.warning("BD en memoria reiniciada.")
        items = st.session_state.lab_service.inventory()
        if items:
            import pandas as pd; st.dataframe(pd.DataFrame([vars(x) for x in items]), use_container_width=True)
        else: st.info("Inventario vacío.")
        st.markdown("#### Snippet de integración")
        st.code(f"import unittest, sqlite3\nfrom src.service import VehicleService\nclass TestLab(unittest.TestCase):\n    def setUp(self):\n        self.conn = sqlite3.connect(\":memory:\")\n        self.svc = VehicleService(self.conn)\n    def tearDown(self):\n        self.conn.close()\n    def test_register_and_list(self):\n        vid = self.svc.register_vehicle(\"{brand}\", \"{model}\", {int(year)})\n        self.assertIsInstance(vid, int)\n        items = self.svc.inventory()\n        self.assertEqual(len(items), 1)\n        self.assertEqual(items[0].brand, \"{brand}\")\n        self.assertEqual(items[0].model, \"{model}\")\n        self.assertEqual(items[0].year, {int(year)})", language="python")

    elif choice=="Desafíos y cobertura (pytest)":
        st.subheader("Desafíos con pytest + cobertura")
        st.markdown("""
**Incluido:**
- `tests_pytest/test_param_calculator.py`: parametrización de funciones.
- `tests_pytest/test_service_stress.py`: estrés con 10/100/500 inserts.
- `pytest.ini` y `.coveragerc` configurados para **cobertura** de `src/`.

**Ejecutar en terminal:**
```bash
pytest -q
pytest -q --maxfail=1 -k add
pytest --cov=src --cov-report=term-missing
```
**Retos extra:**
1) Crear `tests_pytest/conftest.py` con un *fixture* `conn()` que retorne una conexión SQLite en memoria.
2) Medir tiempos de inserción y asertar que estén por debajo de un umbral.
3) Probar `power` con exponentes negativos y fraccionarios usando `math.isclose`.
4) Añadir pruebas de **ramas** para excepciones y entradas inválidas.
""")
        if st.button("▶️ Ejecutar pytest básico (desde la app)"):
            try:
                import pytest; ret = pytest.main(["-q", tests_py_dir])
                st.success(f"pytest finalizó con código: {ret}")
            except Exception as e: st.error(f"Error al ejecutar pytest: {e}")
        with st.expander("Ver archivos de pytest"):
            st.code(read_file(os.path.join(tests_py_dir, "test_param_calculator.py")), language="python")
            st.code(read_file(os.path.join(tests_py_dir, "test_service_stress.py")), language="python")
            st.code(open(os.path.join(project_root, "pytest.ini"),"r",encoding="utf-8").read(), language="ini")
            st.code(open(os.path.join(project_root, ".coveragerc"),"r",encoding="utf-8").read(), language="ini")

    else:
        st.subheader("Créditos"); st.markdown("Hecho con ❤️ para demostrar buenas prácticas de testing en Python + Streamlit.")
