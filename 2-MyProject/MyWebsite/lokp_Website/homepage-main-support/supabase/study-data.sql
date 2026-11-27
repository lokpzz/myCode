-- Apply in Supabase SQL Editor. No service role / secret key is used by the frontend.
create table if not exists public.study_data (
  user_id uuid primary key references auth.users(id) on delete cascade,
  data jsonb not null,
  version bigint not null default 1 check (version > 0),
  updated_at timestamptz not null default now()
);

create table if not exists public.study_sync_operations (
  user_id uuid not null references auth.users(id) on delete cascade,
  operation_id uuid not null,
  result_version bigint not null,
  result_data jsonb not null,
  created_at timestamptz not null default now(),
  primary key (user_id, operation_id)
);

alter table public.study_data enable row level security;
alter table public.study_sync_operations enable row level security;

drop policy if exists "read own study data" on public.study_data;
create policy "read own study data" on public.study_data for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists "insert own study data" on public.study_data;
create policy "insert own study data" on public.study_data for insert to authenticated with check ((select auth.uid()) = user_id);
drop policy if exists "update own study data" on public.study_data;
create policy "update own study data" on public.study_data for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);
drop policy if exists "delete own study data" on public.study_data;
create policy "delete own study data" on public.study_data for delete to authenticated using ((select auth.uid()) = user_id);

drop policy if exists "read own sync operations" on public.study_sync_operations;
create policy "read own sync operations" on public.study_sync_operations for select to authenticated using ((select auth.uid()) = user_id);
drop policy if exists "insert own sync operations" on public.study_sync_operations;
create policy "insert own sync operations" on public.study_sync_operations for insert to authenticated with check ((select auth.uid()) = user_id);

grant select, insert, update, delete on public.study_data to authenticated;
grant select, insert on public.study_sync_operations to authenticated;

create or replace function public.sync_study_data(
  p_data jsonb, p_base_version bigint, p_operation_id uuid
) returns jsonb
language plpgsql
security invoker
set search_path = public
as $$
declare
  v_user uuid := auth.uid();
  v_row public.study_data%rowtype;
  v_op public.study_sync_operations%rowtype;
  v_next bigint;
begin
  if v_user is null then raise exception 'authentication required' using errcode = '42501'; end if;
  if p_data is null or jsonb_typeof(p_data) <> 'object' then raise exception 'invalid study data'; end if;
  if p_operation_id is null then raise exception 'operation id required'; end if;

  -- Serialize writes for one account and make retries idempotent.
  perform pg_advisory_xact_lock(hashtextextended(v_user::text, 0));
  select * into v_op from public.study_sync_operations
    where user_id = v_user and operation_id = p_operation_id;
  if found then
    return jsonb_build_object('status','ok','version',v_op.result_version,'data',v_op.result_data);
  end if;

  select * into v_row from public.study_data where user_id = v_user for update;
  if not found then
    if coalesce(p_base_version,0) <> 0 then
      return jsonb_build_object('status','conflict','version',0,'data',null);
    end if;
    insert into public.study_data(user_id,data,version,updated_at)
      values(v_user,p_data,1,now()) returning * into v_row;
    v_next := 1;
  else
    if v_row.version <> p_base_version then
      return jsonb_build_object('status','conflict','version',v_row.version,'data',v_row.data,'updated_at',v_row.updated_at);
    end if;
    v_next := v_row.version + 1;
    update public.study_data set data=p_data,version=v_next,updated_at=now()
      where user_id=v_user returning * into v_row;
  end if;

  insert into public.study_sync_operations(user_id,operation_id,result_version,result_data)
    values(v_user,p_operation_id,v_next,v_row.data);
  return jsonb_build_object('status','ok','version',v_next,'data',v_row.data,'updated_at',v_row.updated_at);
end;
$$;

revoke all on function public.sync_study_data(jsonb,bigint,uuid) from public, anon;
grant execute on function public.sync_study_data(jsonb,bigint,uuid) to authenticated;
