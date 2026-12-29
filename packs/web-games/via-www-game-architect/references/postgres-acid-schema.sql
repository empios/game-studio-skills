-- Starter PostgreSQL schema for sfgame-style async browser RPGs (via WWW).
-- Design goals: UTC lazy evaluation, world_id sharding/merge-readiness,
-- zero-dupe ACID transactions, append-only ledger, idempotent API & webhooks.

CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- 1. Worlds (sharding s1/s2/EU1 from day 1 -> safe server merges later)
CREATE TABLE worlds (
    world_id      TEXT PRIMARY KEY,               -- e.g. 'eu1', 'pl1', 'merged_eu1_2'
    status        TEXT NOT NULL CHECK (status IN ('open', 'closed', 'merged')),
    merged_into   TEXT REFERENCES worlds(world_id),
    opened_at     TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- 2. Global accounts (GDPR erasure-ready, Argon2id hash stored only server-side)
CREATE TABLE accounts (
    account_id        UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email             TEXT UNIQUE,                -- nullable after GDPR anonymization
    password_hash     TEXT,                       -- Argon2id / scrypt
    email_verified_at TIMESTAMPTZ,
    locale            TEXT NOT NULL DEFAULT 'pl',
    is_banned         BOOLEAN NOT NULL DEFAULT false,
    deleted_at        TIMESTAMPTZ,
    created_at        TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- 3. Characters per world (unique normalized name per world for clean merges)
CREATE TABLE characters (
    character_id      UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    account_id        UUID NOT NULL REFERENCES accounts(account_id),
    world_id          TEXT NOT NULL REFERENCES worlds(world_id),
    name              TEXT NOT NULL,
    name_norm         TEXT NOT NULL,              -- lower(trim(name))
    archetype         TEXT NOT NULL,
    level             INT NOT NULL DEFAULT 1 CHECK (level >= 1),
    xp                BIGINT NOT NULL DEFAULT 0 CHECK (xp >= 0),
    gold              BIGINT NOT NULL DEFAULT 0 CHECK (gold >= 0),
    premium_currency  BIGINT NOT NULL DEFAULT 0 CHECK (premium_currency >= 0),
    -- Lazy-evaluated UTC timers (never trust client Date.now()!)
    adventure_energy  INT NOT NULL DEFAULT 100 CHECK (adventure_energy >= 0),
    energy_updated_at TIMESTAMPTZ NOT NULL DEFAULT now(),
    watch_started_at  TIMESTAMPTZ,
    watch_ends_at     TIMESTAMPTZ,
    arena_cooldown_at TIMESTAMPTZ,
    version           INT NOT NULL DEFAULT 1,     -- optimistic lock counter
    created_at        TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (world_id, name_norm)
);

-- 4. Items (paper-doll slot + rarity + optimistic lock version)
CREATE TABLE items (
    item_id       UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    world_id      TEXT NOT NULL REFERENCES worlds(world_id),
    owner_id      UUID NOT NULL REFERENCES characters(character_id),
    template_code TEXT NOT NULL,
    slot          TEXT NOT NULL,                  -- head, chest, weapon, shield, belt, boots, mount...
    rarity        TEXT NOT NULL CHECK (rarity IN ('common', 'uncommon', 'rare', 'epic', 'legendary')),
    item_level    INT NOT NULL CHECK (item_level >= 1),
    stats_json    JSONB NOT NULL DEFAULT '{}'::jsonb,
    equipped_slot TEXT,
    version       INT NOT NULL DEFAULT 1,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX idx_items_owner ON items(owner_id) WHERE equipped_slot IS NOT NULL;

-- 5. Tavern / timed quests (lazy UTC completion + one-time claim)
CREATE TABLE quests (
    quest_id     UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    character_id UUID NOT NULL REFERENCES characters(character_id),
    template_id  TEXT NOT NULL,
    reward_gold  BIGINT NOT NULL CHECK (reward_gold >= 0),
    reward_xp    BIGINT NOT NULL CHECK (reward_xp >= 0),
    seed         BIGINT NOT NULL,
    started_at   TIMESTAMPTZ NOT NULL DEFAULT now(),
    ends_at      TIMESTAMPTZ NOT NULL,
    claimed_at   TIMESTAMPTZ                      -- MUST be set atomically inside TX!
);

-- 6. Server-computed deterministic battles (browser only replays BattleLog + Skip!)
CREATE TABLE battles (
    battle_id    UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    world_id     TEXT NOT NULL REFERENCES worlds(world_id),
    attacker_id  UUID NOT NULL REFERENCES characters(character_id),
    defender_id  UUID REFERENCES characters(character_id), -- NULL for PvE / dungeon
    battle_type  TEXT NOT NULL CHECK (battle_type IN ('quest', 'dungeon', 'arena', 'guild_war')),
    seed         BIGINT NOT NULL,
    winner_side  TEXT NOT NULL CHECK (winner_side IN ('attacker', 'defender', 'draw')),
    battle_log   JSONB NOT NULL,                  -- compact round events for client replay
    created_at   TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- 7. Async guilds (no requirement for simultaneous online presence)
CREATE TABLE guilds (
    guild_id    UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    world_id    TEXT NOT NULL REFERENCES worlds(world_id),
    name        TEXT NOT NULL,
    name_norm   TEXT NOT NULL,
    treasury    BIGINT NOT NULL DEFAULT 0 CHECK (treasury >= 0),
    bonus_xp    INT NOT NULL DEFAULT 0,
    bonus_gold  INT NOT NULL DEFAULT 0,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now(),
    UNIQUE (world_id, name_norm)
);

CREATE TABLE guild_members (
    guild_id     UUID NOT NULL REFERENCES guilds(guild_id),
    character_id UUID PRIMARY KEY REFERENCES characters(character_id),
    role         TEXT NOT NULL CHECK (role IN ('leader', 'officer', 'member')),
    joined_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);

-- 8. Append-only economy audit ledger (never UPDATE/DELETE rows!)
CREATE TABLE economy_ledger (
    ledger_id     BIGSERIAL PRIMARY KEY,
    world_id      TEXT NOT NULL REFERENCES worlds(world_id),
    character_id  UUID NOT NULL REFERENCES characters(character_id),
    currency      TEXT NOT NULL CHECK (currency IN ('gold', 'premium')),
    delta         BIGINT NOT NULL,                -- positive earn / negative spend
    balance_after BIGINT NOT NULL CHECK (balance_after >= 0),
    reason        TEXT NOT NULL,                  -- e.g. 'quest_claim', 'shop_sell', 'iap_grant'
    ref_id        TEXT,                           -- quest_id, item_id, payment_event_id...
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX idx_ledger_char_time ON economy_ledger(character_id, created_at DESC);

-- 9. API idempotency keys (prevents double-click / multi-tab dupes)
CREATE TABLE idempotency_keys (
    account_id    UUID NOT NULL REFERENCES accounts(account_id),
    idem_key      TEXT NOT NULL,
    request_hash  TEXT NOT NULL,
    status_code   INT NOT NULL,
    response_json JSONB NOT NULL,
    created_at    TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (account_id, idem_key)
);

-- 10. Payment webhook deduplication & EU consumer notice log (MoR / Stripe)
CREATE TABLE payment_events (
    provider_event_id        TEXT PRIMARY KEY,
    provider                 TEXT NOT NULL,       -- 'paddle', 'lemonsqueezy', 'stripe'
    account_id               UUID NOT NULL REFERENCES accounts(account_id),
    amount_minor             INT NOT NULL CHECK (amount_minor > 0),
    iso_currency             TEXT NOT NULL,       -- 'PLN', 'EUR'
    premium_granted          BIGINT NOT NULL CHECK (premium_granted > 0),
    eu_withdrawal_notice_ack TIMESTAMPTZ,         -- audit timestamp (consult counsel per CPC 2026!)
    processed_at             TIMESTAMPTZ NOT NULL DEFAULT now()
);
