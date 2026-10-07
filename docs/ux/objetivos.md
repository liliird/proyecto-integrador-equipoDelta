Integrante 1: Maria 
Rama : ux/objetivos
Que escribir: Qué problema del cliente debería resolver la plataforma y cómo sabrán si lo logró.

1. Problema: Leadsales pierde clientes y se entera tarde. 996 de 3,526 cuentas pagadoras se dieron de baja (aprox. 28%). La baja solo queda registrada cuando ya ocurrio, en ChartMogul o en el formulario de cancelacion, y para entonces ya no hay nada que hacer.

2. Causa raiz: las senales de riesgo existen, pero estan dispersas. Uso mensual (df_panel), morosidad (df_facturacion), tickets (Intercom), reuniones (Samu) y conversaciones (WhatsApp) viven en 7 fuentes distintas. Nadie las ve juntas por account_id.a

3. Que debe hacer la plataforma: alertar antes de la baja. Debe dar una lista priorizada de cuentas en riesgo, con el motivo visible (por ejemplo: "cayo su uso 40% + entro a morosidad + 3 tickets sin resolver"), para que Customer Success actue a tiempo.

4. Como saber si funciona (metrica tecnica): que detecte bajas reales con al menos 30 dias de anticipacion, idealmente 60.
   - Ventana minima: 30 dias. Es un ciclo de facturacion mensual y la resolucion de df_panel (un registro por cuenta por mes). Da tiempo a Customer Success de contactar a la cuenta antes de su siguiente cobro.
   - Ventana deseable: 60 dias. Permite una intervencion completa (llamada, reunion, ajuste de plan o capacitacion) antes de que el cliente decida irse.
   - Una alerta emitida con menos de 30 dias antes de la fecha_baja no cuenta como acierto.
   - Validacion: con el panel de cada mes (t) se predice si la cuenta se da de baja en t+1 (30 dias) y en t+2 (60 dias). Se entrena con marzo a mayo de 2026 y se prueba con junio a agosto.
   - Indicador: % de bajas reales marcadas como riesgo con 30 y con 60 dias de anticipacion, comparado contra no usar modelo.

5. Como saber si funciona (metrica de negocio): que baje el churn. Se compara la tasa de baja mensual y la retencion a 12 meses (Kaplan-Meier) de las cuentas atendidas por la alerta contra un grupo que no la recibio. Si no hay diferencia, la plataforma predice pero no resuelve.