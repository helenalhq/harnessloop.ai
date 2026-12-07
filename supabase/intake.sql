-- Run only in a dedicated HarnessLoop Supabase project.
-- Provision each environment separately. Do NOT set a marker until the project is verified.
begin;
create schema if not exists harnessloop_intake;
revoke all on schema harnessloop_intake from public, anon, authenticated, service_role;

create table harnessloop_intake.config (
  singleton boolean primary key default true check(singleton),
  environment text not null check(environment in ('preview','production'))
);
create table harnessloop_intake.leads (
  id uuid primary key,
  received_at timestamptz not null default now(),
  email text not null check(length(email) between 5 and 254),
  task text not null check(length(task) between 4 and 400),
  outcome text not null check(length(outcome) between 4 and 1200),
  systems text not null check(length(systems) <= 240),
  locale text not null check(locale in ('zh','en')),
  reviewed_at timestamptz
);
create table harnessloop_intake.rate (
  bucket text not null,
  bucket_hour timestamptz not null,
  hits integer not null,
  primary key(bucket,bucket_hour)
);
alter table harnessloop_intake.leads enable row level security;
alter table harnessloop_intake.rate enable row level security;
alter table harnessloop_intake.config enable row level security;

create function public.harnessloop_save_lead(
  p_env text,p_id uuid,p_email text,p_task text,p_outcome text,p_systems text,p_locale text,p_bucket text
) returns text language plpgsql security definer set search_path=pg_catalog as $$
declare old harnessloop_intake.leads%rowtype; n integer; h timestamptz := date_trunc('hour',now());
begin
  if p_env is null or p_bucket is null or p_bucket !~ '^[0-9a-f]{64}$'
    or not exists(select 1 from harnessloop_intake.config where environment=p_env)
    then return 'unavailable'; end if;
  perform pg_advisory_xact_lock(hashtextextended('harnessloop:'||p_id::text,0));
  select * into old from harnessloop_intake.leads where id=p_id;
  if found then
    if (old.email,old.task,old.outcome,old.systems,old.locale) is not distinct from (p_email,p_task,p_outcome,p_systems,p_locale)
      then return 'saved'; end if;
    return 'conflict';
  end if;
  -- Rate buckets have no raw IP and expire on subsequent traffic, or via maintenance.
  delete from harnessloop_intake.rate where bucket_hour<h-interval '24 hours';
  insert into harnessloop_intake.rate(bucket,bucket_hour,hits) values(p_bucket,h,1)
    on conflict(bucket,bucket_hour) do update set hits=rate.hits+1 where rate.hits<6
    returning hits into n;
  if n is null then return 'limited'; end if;
  insert into harnessloop_intake.leads(id,email,task,outcome,systems,locale)
    values(p_id,p_email,p_task,p_outcome,p_systems,p_locale);
  return 'saved';
end;
$$;
revoke all on function public.harnessloop_save_lead(text,uuid,text,text,text,text,text,text) from public, anon, authenticated;
grant execute on function public.harnessloop_save_lead(text,uuid,text,text,text,text,text,text) to service_role;
commit;
