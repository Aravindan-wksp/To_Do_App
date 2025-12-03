create table lookup_codes (
   id                   integer,
   lookup_type_id       integer,
   lookup_code          text not null,
   lookup_code_value    text,
   effective_start_date text,
   effective_end_date   text,
   enabled_flag         text,
   creation_date        text,
   primary key ( id ),
   foreign key ( lookup_type_id )
      references lookup_types ( id ),
   unique ( lookup_type_id,
            lookup_code )
);