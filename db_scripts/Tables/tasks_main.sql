create table tasks_main (
   task_id           integer,
   task_name         text not null,
   task_desc         text,
   task_status_code  text,
   task_status_value text,
   deadline_date     text,
   creation_date     text,
   primary key ( task_id )
);