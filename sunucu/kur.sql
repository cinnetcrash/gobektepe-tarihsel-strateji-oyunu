-- Taş Tepeler çevrimiçi sunucusu. Supabase'de SQL Editor'e olduğu gibi yapıştırıp çalıştır.
-- Yeniden çalıştırmak güvenlidir: tabloları ve oyuncuları silmez, kuralları tazeler.
-- Tablolar dışarı kapalı "tt" şemasındadır. Oyun yalnız en alttaki beş işlevi çağırabilir.
create schema if not exists tt;
revoke all on schema tt from public;

create table if not exists tt.klan (
  id bigint generated always as identity primary key,
  anahtar bytea not null unique,               -- oyuncunun gizli anahtarının özeti; anahtarın kendisi saklanmaz
  ad1 smallint not null, ad2 smallint not null, -- hazır sözcük listesindeki sıra; serbest yazı yok
  yer smallint not null, cag smallint not null, guc real not null, nufus smallint not null,
  kurulus timestamptz not null default now(), son timestamptz not null default now(),
  kalkan timestamptz not null default now() + interval '24 hours',
  sonak timestamptz not null default '-infinity', sonker timestamptz not null default '-infinity'
);
create index if not exists klan_son on tt.klan (son desc);
create table if not exists tt.posta (
  id bigint generated always as identity primary key,
  kime bigint not null references tt.klan on delete cascade,
  kimden bigint not null, ad1 smallint not null, ad2 smallint not null,
  tur text not null, veri jsonb not null, okundu boolean not null default false, zaman timestamptz not null default now()
);
create index if not exists posta_kime on tt.posta (kime, id);
create index if not exists posta_zaman on tt.posta (zaman);
create table if not exists tt.ittifak (
  kimden bigint not null references tt.klan on delete cascade,
  kime bigint not null references tt.klan on delete cascade, primary key (kimden, kime)
);
create index if not exists ittifak_kime on tt.ittifak (kime);
create table if not exists tt.kapi (h text not null, gun date not null, n int not null, primary key (h, gun));
alter table tt.klan enable row level security;
alter table tt.posta enable row level security;
alter table tt.ittifak enable row level security;
alter table tt.kapi enable row level security;

create or replace function tt.ben(p uuid) returns bigint language sql stable set search_path = '' as
$$ select id from tt.klan where anahtar = sha256(convert_to(p::text, 'UTF8')) $$;
create or replace function tt.sinir(x numeric, a numeric, b numeric) returns numeric language sql immutable set search_path = '' as
$$ select greatest(a, least(b, coalesce(x, a))) $$;
create or replace function tt.savunma(guc real, cag smallint) returns real language sql immutable set search_path = '' as
$$ select (guc + 4 + 2 * cag)::real $$;   -- evler ve duvarlar boş köyü de bir ölçüde korur
create or replace function tt.muttefik(a bigint, b bigint) returns boolean language sql stable set search_path = '' as
$$ select exists (select 1 from tt.ittifak where kimden = a and kime = b) and exists (select 1 from tt.ittifak where kimden = b and kime = a) $$;
create or replace function tt.yaz(p_kime bigint, p_kimden bigint, p_tur text, p_veri jsonb) returns void language sql set search_path = '' as
$$ insert into tt.posta (kime, kimden, ad1, ad2, tur, veri) select p_kime, id, ad1, ad2, p_tur, p_veri from tt.klan where id = p_kimden $$;

-- Selam: durumunu bildirir, komşuları ve gelen haberleri alır. İlk çağrıda klanı kurar.
create or replace function public.tt_gir(p_anahtar uuid, p_klan jsonb, p_tut bigint[] default '{}', p_aldim bigint[] default '{}')
returns jsonb language plpgsql security definer set search_path = '' as $$
declare
  ben bigint := tt.ben(p_anahtar); ip text; adet int; bas json := nullif(current_setting('request.headers', true), '')::json;
  a1 smallint := tt.sinir((p_klan->>'ad1')::numeric, 0, 15); a2 smallint := tt.sinir((p_klan->>'ad2')::numeric, 0, 15);
  y smallint := tt.sinir((p_klan->>'yer')::numeric, 0, 6); c smallint := tt.sinir((p_klan->>'cag')::numeric, 0, 9);
  g real := tt.sinir((p_klan->>'guc')::numeric, 0, 200); nf smallint := tt.sinir((p_klan->>'nufus')::numeric, 0, 300);
begin
  if ben is null then
    delete from tt.klan where son < now() - interval '60 days';
    delete from tt.posta where zaman < now() - interval '30 days';
    delete from tt.kapi where gun < current_date;
    -- aynı bağlantıdan günde en çok 30 yeni klan; adres yalnız günlük özet olarak tutulur
    ip := md5(coalesce(bas->>'cf-connecting-ip', split_part(bas->>'x-forwarded-for', ',', 1), '-') || current_date);
    insert into tt.kapi values (ip, current_date, 1) on conflict (h, gun) do update set n = tt.kapi.n + 1 returning n into adet;
    if adet > 30 or (select count(*) from tt.klan) >= 20000 then return jsonb_build_object('hata', 'dolu'); end if;
    insert into tt.klan (anahtar, ad1, ad2, yer, cag, guc, nufus) values (sha256(convert_to(p_anahtar::text, 'UTF8')), a1, a2, y, c, g, nf)
      on conflict (anahtar) do update set son = now() returning id into ben;
  else
    update tt.klan set ad1 = a1, ad2 = a2, yer = y, cag = c, guc = g, nufus = nf, son = now() where id = ben;
    delete from tt.posta where kime = ben and okundu and id = any (p_aldim[1:200]);
  end if;
  update tt.posta set okundu = true where kime = ben and not okundu;
  return jsonb_build_object('id', ben,
    'kalkan', (select greatest(0, ceil(extract(epoch from kalkan - now())))::int from tt.klan where id = ben),
    'komsu', (select coalesce(jsonb_agg(to_jsonb(k)), '[]') from (
      select o.id, o.ad1, o.ad2, o.yer, o.cag, o.nufus, round(tt.savunma(o.guc, o.cag)) guc, o.son > now() - interval '3 minutes' as acik, o.kalkan > now() as kalkan,
        exists (select 1 from tt.ittifak where kimden = ben and kime = o.id) istedim, exists (select 1 from tt.ittifak where kimden = o.id and kime = ben) istedi
      from tt.klan o where o.id <> ben and o.son > now() - interval '14 days' and o.id in (
        select kime from tt.ittifak where kimden = ben union select kimden from tt.ittifak where kime = ben union select unnest(p_tut[1:4])
        union (select id from tt.klan order by son desc limit 200))
      order by tt.muttefik(ben, o.id) desc, o.id = any (p_tut[1:4]) desc, abs(o.cag - c) <= 1 desc, o.son desc limit 4) k),
    'posta', (select coalesce(jsonb_agg(to_jsonb(k)), '[]') from (select id, kimden, ad1, ad2, tur, veri from tt.posta where kime = ben order by id limit 50) k));
end $$;

-- Kervan: mal karşı tarafın ambarına gider.
create or replace function public.tt_kervan(p_anahtar uuid, p_kime bigint, p_ne text, p_n int)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare ben bigint := tt.ben(p_anahtar); n int := tt.sinir(p_n, 1, 320);
begin
  if ben is null or p_kime = ben or p_ne is null or p_ne not in ('food', 'wood', 'stone', 'flint') then return '{"hata":"olmaz"}'; end if;
  perform 1 from tt.klan where id in (ben, p_kime) order by id for update;
  if not exists (select 1 from tt.klan where id = p_kime) then return '{"hata":"yok"}'; end if;
  if (select sonker from tt.klan where id = ben) > now() - interval '15 seconds' then return '{"hata":"sik"}'; end if;
  if (select count(*) from tt.posta where kime = p_kime and tur = 'ker' and zaman > now() - interval '1 day') >= 30 then return '{"hata":"dolu"}'; end if;
  update tt.klan set sonker = now() where id = ben;
  perform tt.yaz(p_kime, ben, 'ker', jsonb_build_object('ne', p_ne, 'n', n));
  return '{"tamam":1}';
end $$;

-- Akın: sonucu sunucu hesaplar, savunan oyunda olmasa da olur. Kaybı sınırlıdır.
create or replace function public.tt_akin(p_anahtar uuid, p_kime bigint, p_kisi int, p_guc real)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare ben bigint := tt.ben(p_anahtar); n int := tt.sinir(p_kisi, 1, 20); g real; b real; q real; ganimet int := 0; s tt.klan; o tt.klan;
begin
  if ben is null or p_kime = ben then return '{"hata":"olmaz"}'; end if;
  perform 1 from tt.klan where id in (ben, p_kime) order by id for update;
  select * into s from tt.klan where id = ben; select * into o from tt.klan where id = p_kime;
  if o.id is null then return '{"hata":"yok"}'; end if;
  if tt.muttefik(ben, o.id) then return '{"hata":"muttefik"}'; end if;
  if s.sonak > now() - interval '2 minutes' then return '{"hata":"sik"}'; end if;
  if o.kalkan > now() then return '{"hata":"kalkan"}'; end if;
  if o.cag < 1 or o.cag < s.cag - 2 then return '{"hata":"zayif"}'; end if;
  g := tt.sinir(p_guc::text::numeric, 0, n * 5); b := tt.savunma(o.guc, o.cag); q := g * (.88 + random() * .24) / b;
  if q >= 1 then ganimet := least(n * 45, 60 + b * 8, 400); end if;
  update tt.klan set sonak = now(), kalkan = least(kalkan, now()) where id = ben;   -- saldıran kendi kalkanını bırakır
  if q >= 1 then update tt.klan set kalkan = now() + interval '8 hours' where id = o.id; end if;
  delete from tt.ittifak where (kimden = ben and kime = o.id) or (kimden = o.id and kime = ben);
  perform tt.yaz(o.id, ben, 'ak', jsonb_build_object('kz', (q >= 1)::int, 'n', n, 'g', ganimet));
  return jsonb_build_object('q', round(q::numeric, 3), 'g', ganimet);
end $$;

-- İttifak iki taraf da isteyince kurulur; bir taraf bozabilir.
create or replace function public.tt_ittifak(p_anahtar uuid, p_kime bigint, p_ac boolean)
returns jsonb language plpgsql security definer set search_path = '' as $$
declare ben bigint := tt.ben(p_anahtar); vardi boolean;
begin
  if ben is null or p_kime = ben or p_ac is null then return '{"hata":"olmaz"}'; end if;
  perform 1 from tt.klan where id in (ben, p_kime) order by id for update;
  if not exists (select 1 from tt.klan where id = p_kime) then return '{"hata":"yok"}'; end if;
  if p_ac then
    if (select count(*) from tt.ittifak where kimden = ben) >= 3 then return '{"hata":"cok"}'; end if;
    insert into tt.ittifak values (ben, p_kime) on conflict do nothing;
    if found and (select count(*) from tt.posta where kime = p_kime and kimden = ben and tur in ('itt', 'boz') and zaman > now() - interval '1 day') < 6 then
      perform tt.yaz(p_kime, ben, 'itt', jsonb_build_object('tam', tt.muttefik(ben, p_kime)::int)); end if;
  else
    vardi := tt.muttefik(ben, p_kime);
    delete from tt.ittifak where (kimden = ben and kime = p_kime) or (kimden = p_kime and kime = ben);
    if vardi then perform tt.yaz(p_kime, ben, 'boz', '{}'); end if;
  end if;
  return jsonb_build_object('tamam', 1, 'tam', tt.muttefik(ben, p_kime));
end $$;

-- Oyuncu ayrılınca her şeyi silinir.
create or replace function public.tt_sil(p_anahtar uuid) returns jsonb language plpgsql security definer set search_path = '' as $$
declare ben bigint := tt.ben(p_anahtar);
begin delete from tt.posta where kimden = ben; delete from tt.klan where id = ben; return '{"tamam":1}'; end $$;

revoke execute on all functions in schema tt from public;
revoke execute on function public.tt_gir(uuid, jsonb, bigint[], bigint[]), public.tt_kervan(uuid, bigint, text, int), public.tt_akin(uuid, bigint, int, real), public.tt_ittifak(uuid, bigint, boolean), public.tt_sil(uuid) from public;
grant execute on function public.tt_gir(uuid, jsonb, bigint[], bigint[]), public.tt_kervan(uuid, bigint, text, int), public.tt_akin(uuid, bigint, int, real), public.tt_ittifak(uuid, bigint, boolean), public.tt_sil(uuid) to anon, authenticated;
notify pgrst, 'reload schema';
