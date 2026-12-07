-- Worked example 1: persistent practice tables
create schema if not exists lesson13;
create table if not exists lesson13.authors (
  id integer primary key, name text not null
);
create table if not exists lesson13.posts (
id integer primary key,
author_id integer references lesson13.authors(id),
title text not null check (length(trim(title)) between 1 and 160)
);
alter table lesson13.authors enable row level security;
alter table lesson13.posts enable row level security;

-- Worked example 1: Related rows
insert into lesson13.authors values (1, 'Ada'), (2, 'Lin')
on conflict (id) do nothing;
insert into lesson13.posts values (10, 1, 'Hello'), (11, 1, 'Launch')
on conflict (id) do nothing;
select count(*) from lesson13.posts;

-- Worked example 2: Join posts to authors
select p.title, a.name as author
from lesson13.posts p
join lesson13.authors a on a.id = p.author_id
order by p.id;

-- Worked example 3: Rollback part of a transaction
begin;
savepoint before_edit;
update lesson13.posts set title = 'Temporary' where id = 10;
rollback to savepoint before_edit;
select title from lesson13.posts where id = 10;
commit;

-- Worked example 4: Index and ownership predicate
create index if not exists lesson13_posts_author_idx on lesson13.posts(author_id);
select id from lesson13.posts
where author_id = 1 order by id;

-- Exercise 1: Authors with no posts
SELECT
  a.name,
  COUNT(p.id) AS post_count
FROM lesson13.authors a
LEFT JOIN lesson13.posts p
  ON a.id = p.author_id
GROUP BY a.id, a.name
ORDER BY a.id;

-- Exercise 2 Atomic Edit
BEGIN;

SAVEPOINT before_edit;

UPDATE lesson13.posts
SET title = 'Updated Title'
WHERE id = 10;

SELECT title
FROM lesson13.posts
WHERE id = 10;

ROLLBACK TO SAVEPOINT before_edit;

SELECT title
FROM lesson13.posts
WHERE id = 10;

COMMIT;