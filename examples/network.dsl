-- Настройки сетевого сервиса
var base_port 8000.0;
var retry_count 3.0;
#[ Параметры вычисляются во время трансляции.
   Комментарий может занимать несколько строк. ]#
dict(
  service = dict(
    port = $base_port + 80.0$,
    retries = $retry_count$,
    backoff = $pow(2.0, 4.0)$
  ),
  timeout = dict(
    connect = $abs(-1.5)$,
    request = 30.0
  )
)
