# SQL 쿼리 검수 규칙

## 심각도 분류

| 등급 | 의미 | 조치 |
|------|------|------|
| 🔴 검수 반려 | 즉시 수정 필수 | 배포 불가 |
| 🟡 수정 요청 | 수정 권장 | 사유 설명 시 예외 가능 |
| ⚠️ 주의 | 확인 필요 | 영향도 검토 후 진행 |

---

## 1. 프로젝트별 네이밍 규칙

### 1.1 Common DB, Shopby

| 항목 | 규칙 | 예시 |
|------|------|------|
| 테이블명 | snake_case (소문자+언더스코어) | `order_item`, `member_info` |
| 컬럼명 | snake_case | `created_at`, `order_no` |
| PK 컬럼 | 테이블명_no | `order_no`, `member_no` |
| 인덱스명 | ix_테이블명_일련번호 | `ix_order_item_01` |

```sql
CREATE TABLE order_item (
    order_item_no BIGINT NOT NULL AUTO_INCREMENT COMMENT '주문상품번호',
    order_no BIGINT NOT NULL COMMENT '주문번호',
    product_no BIGINT NOT NULL COMMENT '상품번호',
    quantity INT NOT NULL DEFAULT 1 COMMENT '수량',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '등록일시',
    PRIMARY KEY (order_item_no),
    INDEX ix_order_item_01 (order_no),
    INDEX ix_order_item_02 (product_no)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='주문상품';
```

### 1.2 고도몰 (godomall DB)

| 항목 | 규칙 | 예시 |
|------|------|------|
| 테이블명 | `es_` 접두사 + camelCase | `es_goods`, `es_orderGoods` |
| 컬럼명 | camelCase | `goodsNm`, `regDt` |
| PK 컬럼 | `sno` (고정) | `sno` |
| 인덱스명 | ix_테이블명_일련번호 | `ix_es_goods_01` |

```sql
CREATE TABLE es_orderGoods (
    sno BIGINT NOT NULL AUTO_INCREMENT COMMENT '일련번호',
    orderNo VARCHAR(20) NOT NULL COMMENT '주문번호',
    goodsNo INT NOT NULL COMMENT '상품번호',
    goodsCnt INT NOT NULL DEFAULT 1 COMMENT '상품수량',
    regDt DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '등록일시',
    PRIMARY KEY (sno),
    INDEX ix_es_orderGoods_01 (orderNo),
    INDEX ix_es_orderGoods_02 (goodsNo)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='주문상품';
```

---

## 2. 공통 코딩 컨벤션 규칙

### 2.1 단일 명사 컬럼명 금지 → 🔴 검수 반려

```sql
-- ❌ 잘못된 예 (단일 명사 → 향후 예약어 충돌 위험)
CREATE TABLE cluster_info (
    host VARCHAR(200),
    port INT,
    name VARCHAR(100),
    status VARCHAR(20)
);

-- ✅ 올바른 예 (복합 명사, snake_case)
CREATE TABLE cluster_info (
    cluster_host VARCHAR(200),
    cluster_port INT,
    cluster_name VARCHAR(100),
    request_status VARCHAR(20)
);
```

> **이유:** 단일 명사(`host`, `port`, `name`, `status`, `type` 등)는 향후 MySQL 예약어로 추가될 수 있으며, 다른 테이블과 JOIN 시 컬럼명 충돌 가능성이 높음. 반드시 **복합 명사(snake_case)** 로 작성할 것.

### 2.2 MySQL 예약어 사용 금지 → 🔴 검수 반려

```sql
-- ❌ 잘못된 예 (예약어 사용)
CREATE TABLE order (
    key VARCHAR(50),
    desc TEXT
);

-- ✅ 올바른 예
CREATE TABLE order_info (
    order_key VARCHAR(50),
    description TEXT
);
```

> **주요 MySQL 예약어:** `order`, `key`, `desc`, `index`, `table`, `column`, `select`, `group`, `by`, `status`, `type`, `value`, `data`, `date`, `time`, `name`

### 2.2 FK(Foreign Key) 사용 금지 → 🔴 검수 반려

```sql
-- ❌ 금지: FK 제약조건
ALTER TABLE order_item
ADD CONSTRAINT fk_order_item_order
FOREIGN KEY (order_no) REFERENCES orders(order_no);

-- ✅ 권장: 인덱스만 추가, 참조 무결성은 애플리케이션에서 처리
ALTER TABLE order_item ADD INDEX ix_order_item_01 (order_no);
```

> **이유:** FK는 대용량 환경에서 성능 저하 및 데드락 유발 가능

### 2.3 AFTER 구문 사용 금지 → 🔴 검수 반려

```sql
-- ❌ 금지: AFTER 사용
ALTER TABLE es_goods ADD COLUMN newColumn VARCHAR(50) AFTER goodsNm;

-- ✅ 권장: AFTER 없이 추가 (맨 뒤에 추가)
ALTER TABLE es_goods ADD COLUMN newColumn VARCHAR(50) NOT NULL DEFAULT '' COMMENT '새컬럼';
```

### 2.4 COMMENT 필수 → 🟡 수정 요청

```sql
-- ❌ COMMENT 누락
ALTER TABLE es_goods ADD COLUMN newFl CHAR(1);

-- ✅ COMMENT 필수
ALTER TABLE es_goods ADD COLUMN newFl CHAR(1) NOT NULL DEFAULT 'n' COMMENT '신규여부(y/n)';
```

> 모든 테이블, 컬럼에 COMMENT 필수

### 2.5 ENUM 타입 사용 금지 → 🟡 수정 요청

```sql
-- ❌ 권장하지 않음: ENUM 타입
CREATE TABLE es_goods (
    goodsDisplayFl ENUM('y','n') NOT NULL DEFAULT 'y' COMMENT '진열여부'
);

-- ✅ 권장: VARCHAR 또는 CHAR 사용
CREATE TABLE es_goods (
    goodsDisplayFl CHAR(1) NOT NULL DEFAULT 'y' COMMENT '진열여부(y/n)'
);

-- ✅ 권장: 다양한 값이 필요한 경우 VARCHAR 사용
CREATE TABLE es_myappPush (
    pushType VARCHAR(15) NOT NULL DEFAULT 'etc' COMMENT '템플릿 카테고리 goods:상품 order:주문 ...'
);
```

---

## 3. DDL 변경 시 주의사항

### 3.1 VARCHAR 크기 확장 제한 → ⚠️ 주의

| Character Set | 안전한 확장 범위 | 초과 시 |
|---------------|------------------|---------|
| utf8mb4 | **63자**까지 | 테이블 락 발생 |
| utf8mb3 | **85자**까지 | 테이블 락 발생 |

```sql
-- ✅ 안전 (utf8mb4 기준)
ALTER TABLE es_goods MODIFY COLUMN goodsNm VARCHAR(50) COMMENT '상품명';

-- ⚠️ 주의 (utf8mb4 기준)
ALTER TABLE es_goods MODIFY COLUMN goodsNm VARCHAR(100) COMMENT '상품명';
-- → VARCHAR(64) 이상으로 변경 시 테이블 락 발생!
```

> **계산 공식:** 최대길이 × 바이트수 ≤ 255
> - utf8mb4: 255 ÷ 4 = **63자**
> - utf8mb3: 255 ÷ 3 = **85자**

### 3.2 컬럼 타입 변경 시 테이블 락 → ⚠️ 주의

| 변경 유형 | 락 발생 | 대안 |
|-----------|---------|------|
| VARCHAR → TEXT | 🔴 락 | 서비스 점검 시간 활용 |
| INT → BIGINT | 🔴 락 | pt-online-schema-change |
| DATETIME → TIMESTAMP | 🔴 락 | 서비스 점검 시간 활용 |

### 3.3 MODIFY 시 기존 속성 유지 필수 → 🔴 검수 반려

```sql
-- ❌ 기존 속성 유실
ALTER TABLE es_goods MODIFY COLUMN goodsNm VARCHAR(60);
-- 결과: NOT NULL, DEFAULT, COMMENT 모두 사라짐!

-- ✅ 올바른 MODIFY (모든 속성 유지)
ALTER TABLE es_goods MODIFY COLUMN goodsNm VARCHAR(60) NOT NULL DEFAULT '' COMMENT '상품명';
```

> **반드시 기존 컬럼 정보 확인 후 MODIFY:**
> ```sql
> SHOW CREATE TABLE 테이블명;
> DESC 테이블명;
> ```

---

## 4. SQL 예제

### 4.1 테이블 생성

**Common / Shopby 스타일**
```sql
CREATE TABLE member_point (
    member_point_no BIGINT NOT NULL AUTO_INCREMENT COMMENT '회원포인트번호',
    member_no BIGINT NOT NULL COMMENT '회원번호',
    point_type CHAR(1) NOT NULL DEFAULT 'E' COMMENT '포인트유형(E:적립,U:사용,C:취소)',
    point INT NOT NULL DEFAULT 0 COMMENT '포인트',
    description VARCHAR(200) COMMENT '설명',
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '등록일시',
    PRIMARY KEY (member_point_no),
    INDEX ix_member_point_01 (member_no)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='회원포인트';
```

**고도몰 스타일**
```sql
CREATE TABLE es_memberPoint (
    sno BIGINT NOT NULL AUTO_INCREMENT COMMENT '일련번호',
    memNo INT NOT NULL COMMENT '회원번호',
    pointType VARCHAR(10) NOT NULL DEFAULT 'earn' COMMENT '포인트유형(earn:적립,use:사용,cancel:취소)',
    point INT NOT NULL DEFAULT 0 COMMENT '포인트',
    memo VARCHAR(200) COMMENT '메모',
    regDt DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '등록일시',
    PRIMARY KEY (sno),
    INDEX ix_es_memberPoint_01 (memNo),
    INDEX ix_es_memberPoint_02 (regDt)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='회원포인트';
```

### 4.2 인덱스 추가

```sql
-- 기존 인덱스 확인
SHOW INDEX FROM es_goods;

-- 인덱스 추가 (기존 인덱스 번호 확인 후)
ALTER TABLE es_goods ADD INDEX ix_es_goods_03 (cateCd, goodsDisplayFl);

-- 복합 인덱스 (자주 조회되는 조건 순서대로)
ALTER TABLE es_goods ADD INDEX ix_es_goods_04 (mallSno, cateCd, regDt);
```

### 4.3 컬럼 변경

```sql
-- 컬럼 추가
ALTER TABLE es_goods ADD COLUMN newFl CHAR(1) NOT NULL DEFAULT 'n' COMMENT '신규여부(y/n)';

-- 컬럼명 변경
ALTER TABLE es_goods CHANGE COLUMN oldColumn newColumn VARCHAR(50) NOT NULL DEFAULT '' COMMENT '새컬럼명';

-- 컬럼 삭제
ALTER TABLE es_goods DROP COLUMN unusedColumn;
```

### 4.4 데이터 INSERT/UPDATE

```sql
-- INSERT
INSERT INTO es_goods (goodsNm, cateCd, regDt)
VALUES ('테스트상품', '001', NOW());

-- UPDATE (WHERE 조건 필수!)
UPDATE es_goods
SET goodsNm = '변경된상품명', modDt = NOW()
WHERE goodsNo = 12345;

-- DELETE (WHERE 조건 필수!)
DELETE FROM es_goods WHERE goodsNo = 12345;
```

---

## 5. 자체 검수 체크리스트

### 기본 검증
- [ ] 배포일이 명시되어 있는가?
- [ ] 개발보안 요건 자가진단을 완료했는가?

### 네이밍 규칙
- [ ] 테이블/컬럼명이 프로젝트 규칙을 따르는가?
- [ ] MySQL 예약어를 사용하지 않았는가?
- [ ] 인덱스명이 `ix_테이블명_순번` 형식인가?

### SQL 검증
- [ ] 백업 SQL이 작성되어 있는가?
- [ ] 롤백 SQL이 작성되어 있는가?
- [ ] 대용량 테이블인 경우 락 영향을 검토했는가?

### 성능 검증
- [ ] 인덱스 카디널리티가 적절한가?
- [ ] FULLTEXT 사용 시 `ngram_token_size` 설정을 확인했는가?

---

## 6. 자주 발생하는 실수와 해결방법

### 6.1 백업/롤백 SQL 관련

| 실수 | 해결방법 |
|------|----------|
| 백업 SQL 미작성 | `CREATE TABLE zz_테이블_날짜 LIKE 원본; INSERT INTO zz_테이블_날짜 SELECT * FROM 원본 WHERE 조건;` |
| 롤백 SQL 미작성 | 모든 DDL/DML에 롤백 쿼리 필수 |
| DROP TABLE 롤백 누락 | 삭제 전 `CREATE TABLE zz_백업 AS SELECT * FROM 원본;` |

### 6.2 인덱스 관련

| 실수 | 해결방법 |
|------|----------|
| 네이밍 규칙 미준수 | `ix_테이블명_순번` 형식으로 수정 |
| 기존 인덱스와 중복 | `SHOW INDEX FROM 테이블명;`으로 확인 |
| 낮은 카디널리티 단독 인덱스 | 복합 인덱스로 변경 검토 |

### 6.3 MODIFY 관련

| 실수 | 해결방법 |
|------|----------|
| 기존 속성 유실 | `SHOW CREATE TABLE`로 기존 속성 확인 후 MODIFY |
| COMMENT 누락 | 모든 MODIFY에 기존 COMMENT 포함 |
