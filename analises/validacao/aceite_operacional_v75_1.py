"""Aceite local V75.1, sem upload das bases. Requer Python, playwright e openpyxl.
Executar na raiz do repositório: python analises/validacao/aceite_operacional_v75_1.py
Instalar dependências: python -m pip install playwright openpyxl
Instalar Chromium: python -m playwright install chromium
Opcional Windows/Excel instalado: python -m pip install pywin32; adicionar --excel-nativo.
"""
import argparse, json, math, hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright
from openpyxl import load_workbook

ROOT=Path(__file__).resolve().parents[2]
HTML=ROOT/"analises/atual/Forecast_AS_v75_1_CANDIDATA.html"
BASES=ROOT/"bases"
EXPECTED={"sku":411,"pairs":5343,"valid":4510,"offer":3258277.8793021697,"demand":863971.12,"realized":156428.30,"pending":855644.138894,"free":203133.042536}
NAMES=["CAD Outubro 26.xlsx","Dinamica O9 total.1.1.xlsx","Halking.xlsx","Alocação WSNP.zip.xlsx","Produção 07.12.xlsx","APOIO - Calendário.xlsx","2026.12.9_08.49 ExportReportMeshPlanning.csv","FUI AS.xlsx","Cubo Hl.xlsx","Volume_Pendente_09-12-2026.csv"]
TIMEOUT=240000
def close_enough(a,b): return isinstance(a,(float,int)) and math.isclose(a,b,abs_tol=0.01,rel_tol=0)
def snapshot(page):
    return page.evaluate("""async()=>{let a=snapshotAggregate69();if(!a)throw Error('Sem prévia');let t=a.summary,m=await sourceSnapshot65(false);return {sku:t.count,pairs:t.pairs,valid:t.known,offer:t.offer,demand:t.d,realized:t.r,pending:t.p,free:t.free,commercials:a.coms,manifest:m.map(({key,name,size,sha256})=>({key,name,size,sha256})),filters:window.getPreviewFilters65(),entries:entriesSnapshot(),networks:networkList,rows:networkRows}}""")
def baseline(s):
    for k,v in EXPECTED.items():
        if not close_enough(s[k],v): raise AssertionError(f"{k}: {s[k]} != {v}")
    assert len(s["commercials"])==13 and len(s["manifest"])==10
def download(page,selector,path):
    with page.expect_download(timeout=TIMEOUT) as info:
        page.evaluate(f"()=>document.querySelector({json.dumps(selector)}).click()")
    info.value.save_as(str(path))
def main():
    parser=argparse.ArgumentParser();parser.add_argument("--excel-nativo",action="store_true");parser.add_argument("--output",default="aceite_v75_1_local");args=parser.parse_args()
    out=Path(args.output).resolve();out.mkdir(parents=True,exist_ok=True)
    report={"version":"v75_1","status":"FAIL","checks":{}}
    path=out/"relatorio_aceite.json"
    errors=[]
    try:
        sources=[BASES/n for n in NAMES]
        assert HTML.is_file() and all(p.is_file() for p in sources),"HTML ou base ausente"
        source_hash={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sources}
        with sync_playwright() as pw:
            browser=pw.chromium.launch(headless=True)
            context=browser.new_context(accept_downloads=True)
            page=context.new_page();page.set_default_timeout(TIMEOUT);page.on("pageerror",lambda e:errors.append(str(e)))
            page.goto(HTML.as_uri())
            page.locator("#batchFiles").set_input_files([str(x) for x in sources])
            page.wait_for_function("()=>roles65().every(k=>!!rawFiles[k])&&!document.getElementById('batchChoose').disabled")
            page.evaluate("async()=>await document.getElementById('integrate').onclick()")
            page.evaluate("""()=>{let e=document.getElementById('com');e.value='109';e.dispatchEvent(new Event('change'));window.setPreviewFilters65({commercial:null,cluster:null,activity:null,promo:null});document.getElementById('scopePreview').selectedIndex=0;document.getElementById('searchPreview').value='';for(let x of document.querySelectorAll('#filterPreview input'))x.checked=true;refreshPreview()}""")
            s=snapshot(page);baseline(s)
            assert all(m["sha256"]==source_hash[m["name"]] for m in s["manifest"]),"SHA original divergente ou indisponível"
            report["checks"]["raw_sources_and_aggregate"]=True
            # Proposta de teste local, com recorte múltiplo. Nenhuma base é modificada.
            page.evaluate("""()=>{let h=document.getElementById('entries');h.innerHTML='';add('188565',100,'HL','Teste local',true);window.setPreviewFilters65({commercial:['109','635']});calculate()}""")
            before=snapshot(page)
            assert before["commercials"]==["109","635"]
            portable=out/"forecast_v75_1_reabertura.html";download(page,"#saveHTMLBase37",portable)
            reopened=context.new_page();reopened.on("pageerror",lambda e:errors.append(str(e)))
            reopened.goto(portable.as_uri());reopened.wait_for_function("()=>!window.forecastRestoring73&&document.getElementById('sessionmsg').textContent.includes('10/10')")
            after=snapshot(reopened)
            for key in ("manifest","commercials","filters","entries","networks","rows"):
                assert before[key]==after[key],f"Reabertura divergente: {key}"
            for key in EXPECTED:
                assert close_enough(before[key],after[key]),f"Reabertura divergente: {key}"
            report["checks"]["reopen_real_sources_filters_proposal"]=True
            session=out/"forecast_v75_1_sessao.json";download(reopened,"#saveSession",session)
            restored=context.new_page();restored.on("pageerror",lambda e:errors.append(str(e)))
            restored.goto(HTML.as_uri());restored.locator("#sessionFile").set_input_files(str(session))
            restored.wait_for_function("()=>!window.forecastRestoring73&&document.getElementById('sessionmsg').textContent.includes('10/10')")
            js=snapshot(restored)
            for key in ("manifest","commercials","filters","entries","networks","rows"):
                assert before[key]==js[key],f"JSON divergente: {key}"
            for key in EXPECTED:
                assert close_enough(before[key],js[key]),f"JSON divergente: {key}"
            report["checks"]["json_restore_real_sources"]=True
            restored.close()
            reopened.evaluate("()=>{window.setPreviewFilters65({commercial:null});document.getElementById('excelScope').value='all';refreshPreview()}")
            baseline(snapshot(reopened))
            reopened.evaluate("()=>{showStep('previsao');document.getElementById('matrix75').scrollIntoView()}")
            reopened.set_viewport_size({"width":1440,"height":1000});reopened.screenshot(path=str(out/"matriz_desktop.png"))
            reopened.set_viewport_size({"width":390,"height":844});reopened.screenshot(path=str(out/"matriz_mobile.png"))
            reopened.set_viewport_size({"width":1440,"height":1000})
            report["checks"]["visual_screenshots"]="CAPTURED_REQUIRES_REVIEW"
            workbook=out/"forecast_v75_1.xlsx";download(reopened,"#xlsx",workbook)
            wb=load_workbook(workbook,read_only=True,data_only=False)
            for name,rows in [("Resumo SKU filtro",412),("Resumo por comercial",14),("Detalhe SKU comercial",5344),("Matriz de decisão",5344)]:
                assert name in wb.sheetnames and wb[name].max_row==rows,f"Aba inválida: {name}"
            assert wb["Resumo SKU filtro"]["K2"].data_type=="f"
            assert wb["Resumo SKU filtro"]["E2"].data_type=="f"
            assert wb["Historico S&OP"]["AT5"].value=="Projeção mensal rede HL"
            assert wb["Historico S&OP"]["AT6"].data_type=="f"
            wb.close()
            report["checks"]["excel_packaging_and_formulas"]=True
            browser.close()
        assert not errors,errors
        report["checks"]["browser_page_errors"]=0
        if args.excel_nativo:
            import win32com.client
            app=win32com.client.DispatchEx("Excel.Application");app.Visible=False;app.DisplayAlerts=False
            book=None
            try:
                book=app.Workbooks.Open(str(workbook));app.CalculateFullRebuild()
                ws=book.Worksheets("KPIs do filtro")
                actual={ws.Cells(i,1).Value:ws.Cells(i,2).Value for i in range(1,ws.UsedRange.Rows.Count+1)}
                for label,key in [("Demanda AS HL","demand"),("Realizado AS HL","realized"),("Pendente AS HL","pending"),("Disponibilidade AS total HL","offer")]:
                    assert close_enough(actual.get(label),EXPECTED[key]),f"Excel nativo divergente: {label}"
                book.Save();report["checks"]["excel_native_recalculation"]=True
            finally:
                if book is not None:book.Close(False)
                app.Quit()
        else:report["checks"]["excel_native_recalculation"]="NOT_RUN"
        report["status"]="PASS" if args.excel_nativo else "PASS_BROWSER_AND_XLSX_NATIVE_EXCEL_PENDING"
    except Exception as ex:
        report["error"]=repr(ex);report["browser_errors"]=errors;raise
    finally:
        path.write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
        print(path)
if __name__=="__main__":main()
