create table lookup_types (
   id               integer,
   lookup_type      text not null unique,
   lookup_type_desc text,
   creation_date    text,
   primary key ( id )
);