-- Параметры школьной информационной системы
var class_size 24.0;
var lesson_minutes 45.0;
dict(
  school = dict(
    capacity = $class_size * 20.0$,
    lesson = dict(
      duration = $lesson_minutes$,
      break = $lesson_minutes / 3.0$
    )
  ),
  storage = dict(
    quota_gb = $pow(2.0, 8.0)$,
    archive_gb = 64.0
  )
)
