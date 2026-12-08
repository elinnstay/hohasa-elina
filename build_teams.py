#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hohasa-elina/index.html 을 6개 팀별 구성으로 개편한다(도트 비서실 그림·디자인 톤 유지)."""
import io, re, sys, datetime

PATH = "index.html"
html = io.open(PATH, encoding="utf-8").read()

# ---------- 1) CSS 추가 ----------
EXTRA_CSS = """
    /* ── 6개 팀별 개편 ── */
    .team-nav {
      display: flex; gap: 6px; overflow-x: auto;
      padding: 2px 2px 6px; margin: 0 -2px 6px;
      scrollbar-width: none;
    }
    .team-nav::-webkit-scrollbar { display: none; }
    .team-chip {
      flex: 0 0 auto;
      border: 1px solid var(--border); background: var(--card); color: var(--muted);
      font-size: 11.5px; font-weight: 700; font-family: inherit;
      padding: 6px 11px; border-radius: 999px; cursor: pointer; white-space: nowrap;
      transition: background .15s, color .15s, border-color .15s;
    }
    .team-chip.active {
      background: var(--lilac-deep); border-color: var(--lilac-deep); color: #fff;
    }
    .team-card {
      background: var(--card); border: 1px solid var(--border);
      border-radius: 20px; padding: 12px 13px 11px;
      box-shadow: var(--shadow); margin-bottom: 10px;
    }
    .team-head {
      display: flex; align-items: center; justify-content: space-between; gap: 8px;
      padding-bottom: 8px; margin-bottom: 6px;
      border-bottom: 1px dashed var(--border);
    }
    .team-name { display: flex; align-items: center; gap: 7px; font-size: 14px; font-weight: 800; letter-spacing: -0.3px; }
    .team-name .ico { font-size: 16px; }
    .team-count { font-size: 10px; font-weight: 700; color: var(--lilac-deep); background: var(--lilac-soft); padding: 3px 8px; border-radius: 999px; white-space: nowrap; }
    .team-group { margin-top: 6px; }
    .team-group-label { font-size: 10.5px; font-weight: 800; margin-bottom: 3px; display: flex; align-items: center; gap: 5px; }
    .g-done { color: var(--mint-text); }
    .g-doing { color: var(--lilac-deep); }
    .g-wait { color: var(--amber-text); }
    .todo { display: flex; gap: 6px; align-items: flex-start; font-size: 12px; color: var(--text); padding: 2.5px 0; line-height: 1.42; }
    .todo .dot { flex: 0 0 auto; width: 4px; height: 4px; border-radius: 50%; margin-top: 7px; background: #C9C0DA; }
    .todo.is-done { color: var(--muted); }
    .todo small { display: block; font-size: 10.5px; color: #958DA6; font-weight: 600; }
    .tag { display: inline-block; font-size: 9.5px; font-weight: 800; padding: 1px 6px; border-radius: 999px; margin-left: 4px; vertical-align: 1px; }
    .tag-rose { background: var(--rose-soft); color: var(--rose-text); }
    .tag-amber { background: var(--amber-soft); color: var(--amber-text); }
    .tag-mint { background: var(--mint-soft); color: var(--mint-text); }
"""
html = html.replace("  </style>", EXTRA_CSS + "  </style>", 1)

# ---------- 2) 요약 스트립 ----------
old_strip = re.search(r'    <section class="summary-strip">.*?</section>', html, re.S).group(0)
new_strip = '''    <section class="summary-strip">
      <div class="stat-box">
        <div class="stat-num">6개 팀</div>
        <div class="stat-label">팀별 분담</div>
      </div>
      <div class="stat-box">
        <div class="stat-num">10건</div>
        <div class="stat-label">확인 대기</div>
      </div>
      <div class="stat-box">
        <div class="stat-num">8종</div>
        <div class="stat-label">자동화 가동</div>
      </div>
    </section>'''
html = html.replace(old_strip, new_strip, 1)

# ---------- 3) 팀 카드 정의 ----------
def group(kind, label, items):
    lis = "".join(items)
    return f'''          <div class="team-group">
            <div class="team-group-label {kind}">{label}</div>
            {lis}
          </div>'''

def todo(text, small=None, done=False, tag=None):
    cls = "todo is-done" if done else "todo"
    mark = "✓ " if done else ""
    t = f'<span class="tag {tag[1]}">{tag[0]}</span>' if tag else ""
    s = f"<small>{small}</small>" if small else ""
    return f'<div class="{cls}"><span class="dot"></span><span>{mark}{text}{t}{s}</span></div>'

TEAMS = [
    ("guest", "💬", "게스트 응대·예약팀", "완료 3 · 진행 1 · 대기 4",
     group("g-done", "✅ 오늘 완료", [
         todo("트립닷컴 402호 1월 예약 답장 발송 · 숙박일지 기록", done=True),
         todo("에어비앤비 · 트립닷컴 자동메시지 보강", done=True),
         todo("브로셔 1234 수정본 반영", done=True),
     ]) +
     group("g-doing", "🔄 진행 중", [
         todo("고급 호텔형 디지털 가이드 · 약도 제작", small="호실 안내·주변 정보 한 장으로"),
     ]) +
     group("g-wait", "⏳ 대기", [
         todo("재예약 · 미응대 문의 답장 2건", small="방향 주시면 바로 초안"),
         todo("호스트 후기 작성 2건"),
         todo("401호 장박 게스트 샤워기 현장 확인", small="수압 저하 · 현장 점검 필요", tag=("긴급", "tag-rose")),
     ])),
    ("facility", "🔧", "시설·물품팀", "진행 2 · 대기 1",
     group("g-doing", "🔄 진행 중", [
         todo("탈취 방향제 공동구매 처리", small="수량·배송지 확정 후 주문"),
         todo("401호 상세페이지 사진·문구 기준 정리", small="사진 캡션·본문 기준 유지"),
     ]) +
     group("g-wait", "⏳ 대기", [
         todo("4층 공용화장실 도어 교체", small="을지로 업체 4곳 전화 견적 → 선택 대기"),
     ])),
    ("subsidy", "🏛️", "정산·지원사업팀", "대기 2",
     group("g-wait", "⏳ 대기 · 결정 필요", [
         todo("12/10 마감 지원사업 2건 신청 여부 결정", small="중기부 온라인 홍보 · 문체부 외국인 부가세 환급 특례숙박시설 지정신청", tag=("D-2", "tag-rose")),
         todo("트립닷컴 1월 예약 2건 확정 처리 · 11월 정산 인출", small="eBooking 처리 대기"),
     ])),
    ("expand", "🏢", "확장팀(2호점)", "진행 1",
     group("g-doing", "🔄 진행 중", [
         todo("매일 10:00 사대문권 통층 상가 매물 갱신 검토", small="신규·미노출 매물 체크 후 요약"),
     ])),
    ("security", "🔐", "보안·계정팀", "대기 2",
     group("g-wait", "⏳ 대기 · 확인 필요", [
         todo("부킹닷컴 새 기기 로그인 본인 여부 확인"),
         todo("구글 My Files 접근 허용 본인·뮤즈 작업 여부 확인"),
     ])),
    ("finance", "📊", "회계팀", "완료 1 · 진행 1 · 대기 1",
     group("g-done", "✅ 완료", [
         todo("토스뱅크 11~12월 거래내역 분석", done=True),
     ]) +
     group("g-wait", "⏳ 대기", [
         todo("상세 대사 · 카드 사용처 확인", small="거래별 분류 검토"),
     ]) +
     group("g-doing", "🔄 진행 중", [
         todo("카드 40만 원 실적 관리 · 부가세·매출 대사"),
     ])),
]

cards = []
for key, ico, name, count, body in TEAMS:
    cards.append(f'''      <div class="team-card" data-team="{key}">
        <div class="team-head">
          <div class="team-name"><span class="ico">{ico}</span><span>{name}</span></div>
          <div class="team-count">{count}</div>
        </div>
{body}
      </div>''')

panel_all = '''    <!-- 팀별(전체) 패널 -->
    <div id="panel-all" class="tab-panel active">
      <div class="section-title">🏢 6개 팀별 진행 상황 <span>팀을 눌러 좁혀 보기</span></div>
      <div class="team-nav">
        <button class="team-chip active" data-team="all">전체</button>
        <button class="team-chip" data-team="guest">💬 게스트</button>
        <button class="team-chip" data-team="facility">🔧 시설</button>
        <button class="team-chip" data-team="subsidy">🏛️ 정산·지원</button>
        <button class="team-chip" data-team="expand">🏢 확장</button>
        <button class="team-chip" data-team="security">🔐 보안</button>
        <button class="team-chip" data-team="finance">📊 회계</button>
      </div>
''' + "\n".join(cards) + '''
    </div>

'''

# ---------- 4) 일정 · 대기 · 메모 패널 ----------
def full_card(badge_cls, badge, title, desc, meta=None):
    m = f'\n          <div class="card-meta">{meta}</div>' if meta else ""
    return f'''        <div class="card full">
          <span class="badge {badge_cls}">{badge}</span>
          <div class="card-title">{title}</div>
          <div class="card-desc">{desc}</div>{m}
        </div>'''

panel_schedule = '''    <!-- 일정 탭 -->
    <div id="panel-schedule" class="tab-panel">
      <div class="section-title">📅 오늘(12.8) · 내일(12.9) 상세</div>
      <div class="grid-2">
''' + full_card("b-lilac", "12.8 (화) 오늘", "08:00 스레드 발송 완료 · 회화 전화 18회차 내일 이월",
                 "401호 12월 중순 6인 문의 사전승인 완료 · (참고) 12.8~12 K-DEX 2026 국제방위산업전") + "\n" + \
    full_card("b-peach", "12.9 (수) 내일", "08:00 호스텔 실전 영어·중국어 회화 전화 18회차",
              "오전 자동 루틴: 08:00 스레드 · 08:30 브리핑 · 09:30 사진 · 10:00 사대문 매물") + '''
      </div>

      <div class="section-title">🤖 팀별 자동 루틴 <span>정상 가동 중</span></div>
      <div class="grid-2">
        <div class="card">
          <span class="badge b-auto">10분마다 · 💬 게스트팀</span>
          <div class="card-title">메일·예약 알림</div>
          <div class="card-desc">Gmail·네이버 메일·예약관리 시트 실시간 감지</div>
        </div>
        <div class="card">
          <span class="badge b-auto">1시간마다 · 🔧 시설팀</span>
          <div class="card-title">세탁 · 달력막대</div>
          <div class="card-desc">세탁일정 23건 100% 일치 · 달력막대 55회차</div>
        </div>
        <div class="card">
          <span class="badge b-auto">매일 08:00 · 💬 게스트팀</span>
          <div class="card-title">스레드 발송</div>
          <div class="card-desc">호스텔 자료·글·이미지 매일 아침 발송</div>
        </div>
        <div class="card">
          <span class="badge b-auto">매일 09:30 · 💬 게스트팀</span>
          <div class="card-title">사진 정리</div>
          <div class="card-desc">401·402호 사진 회차 관리</div>
        </div>
        <div class="card">
          <span class="badge b-auto">매일 10:00 · 🏢 확장팀</span>
          <div class="card-title">사대문 매물</div>
          <div class="card-desc">통층 상가 매물 신규·미노출 체크</div>
        </div>
        <div class="card">
          <span class="badge b-auto">월·목 09:30 · 🏛️ 정산팀</span>
          <div class="card-title">정책자금 공고 스캔</div>
          <div class="card-desc">소상공인·관광숙박 지원사업 공고 수집</div>
        </div>
        <div class="card full">
          <span class="badge b-auto">매일 08:30 · 20:30 · 전체</span>
          <div class="card-title">아침·저녁 브리핑 + 이 비서실 갱신</div>
          <div class="card-desc">6개 팀별 분류 그대로 오늘 할 일·확인 대기를 새로 채웁니다</div>
        </div>
      </div>
    </div>

'''

pending = [
    ("💬 게스트팀", "게스트 응대 4건",
     "재예약·미응대 문의 답장 2건 &amp; 호스트 후기 2건 · 401호 장박 게스트 샤워기 현장 확인", "b-wait"),
    ("🏛️ 정산·지원팀", "지원사업 2건 · D-2 (12.10 마감)",
     "중기부 4차 온라인 홍보 지원사업 &amp; 문체부 외국인 부가세 환급 특례숙박시설 지정신청", "b-peach"),
    ("🏛️ 정산·지원팀", "트립닷컴 1월 예약 2건 확정 · 11월 정산 인출", "eBooking 처리 대기", "b-wait"),
    ("🔧 시설팀", "4층 공용화장실 도어 교체", "을지로 업체 4곳 전화 견적 → 조건 비교 후 선택", "b-wait"),
    ("🔐 보안·계정팀", "부킹닷컴 새 기기 로그인 · 구글 My Files 접근 허용", "본인·뮤즈 작업 여부 확인 필요", "b-urgent"),
    ("📊 회계팀", "토스뱅크 상세 대사 · 카드 사용처 확인", "거래별 분류 후 부가세·매출 대사로 연결", "b-wait"),
]
panel_pending = '''    <!-- 대기 탭 -->
    <div id="panel-pending" class="tab-panel">
      <div class="section-title">⏳ 팀별 확인 대기 <span>10건</span></div>
      <div class="grid-2">
''' + "\n".join(full_card(cls, team, title, desc) for team, title, desc, cls in pending) + '''
      </div>
    </div>

'''

panel_memo = '''    <!-- 메모/관심사 탭 -->
    <div id="panel-memo" class="tab-panel">
      <div class="section-title">📝 최근 메모 · 관심사</div>
      <div class="grid-2">
        <div class="card full">
          <span class="badge b-lilac">🏢 확장팀 · 매물</span>
          <div class="card-title">사대문 통층 상가 매물 18회차 (상위 13건 유지)</div>
          <div class="card-desc">관훈동 220㎡ 7일째 미노출 · 신규 참고 3건(인사동·관철동) · 다음 액션 카드 대기</div>
        </div>
        <div class="card full">
          <span class="badge b-auto">💬 게스트팀 · 12.15 재점검</span>
          <div class="card-title">에어비앤비 401·402호 전환율 개선 추적</div>
          <div class="card-desc">개선 전 0.11% · 12/4 실측 30일 0.10%/7일 0.16% · 12/15 10:00 재비교 예정</div>
        </div>
        <div class="card">
          <span class="badge b-peach">🔧 시설팀 · 수리</span>
          <div class="card-title">4층 공용화장실 도어</div>
          <div class="card-desc">ABS 도어+문틀 38~55만 · 중구·을지로 4곳 대리 전화 대기</div>
        </div>
        <div class="card">
          <span class="badge b-wait">📊 회계팀 · 금융</span>
          <div class="card-title">토스뱅크·카드 실적</div>
          <div class="card-desc">토스 거래내역 분석 완료(생년월일 비번) · 카드 40만 원 추적</div>
        </div>
      </div>
    </div>
'''

# ---------- 5) 패널 블록 교체 ----------
start = html.index("    <!-- 전체 / 홈 패널 -->")
end = html.index('  </div>\n\n  <nav class="bottom-nav"')
html = html[:start] + panel_all + panel_schedule + panel_pending + panel_memo + html[end:]

# ---------- 6) 하단 탭 이름 · 스크립트 ----------
html = html.replace('<button class="nav-btn active" data-tab="all"><span class="ico">🏠</span><span>전체</span></button>',
                    '<button class="nav-btn active" data-tab="all"><span class="ico">🏢</span><span>팀별</span></button>', 1)

OLD_JS_TAIL = "    });\n  </script>"
NEW_JS = """    });

    // 팀 칩 필터
    const chips = document.querySelectorAll('.team-chip');
    const teamCards = document.querySelectorAll('.team-card');
    chips.forEach(chip => {
      chip.addEventListener('click', () => {
        const team = chip.dataset.team;
        chips.forEach(c => c.classList.toggle('active', c === chip));
        teamCards.forEach(card => {
          card.style.display = (team === 'all' || card.dataset.team === team) ? '' : 'none';
        });
        document.getElementById('panel-all').scrollIntoView({ behavior: 'smooth', block: 'start' });
      });
    });
  </script>"""
assert OLD_JS_TAIL in html
html = html.replace(OLD_JS_TAIL, NEW_JS, 1)

# ---------- 7) 기준 시각 ----------
stamp = datetime.datetime.now().strftime("%m.%d %H:%M")
html = re.sub(r'<div class="updated">[^<]*</div>', f'<div class="updated">{stamp} 기준</div>', html, count=1)

io.open(PATH, "w", encoding="utf-8").write(html)
print("OK bytes=%d stamp=%s" % (len(html.encode("utf-8")), stamp))
