def _hallmark_svg(size_classes: str) -> str:
    """Return the minimal EK typographic stamp hallmark SVG with Tailwind sizing classes."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" '
        f'class="{size_classes}" aria-hidden="true">'
        '<rect x="2" y="2" width="60" height="60" rx="14" fill="#1B4332"/>'
        '<rect x="6.5" y="6.5" width="51" height="51" rx="10" fill="none" stroke="#C8A253" stroke-width="1.6"/>'
        '<rect x="9.5" y="9.5" width="45" height="45" rx="7.5" fill="none" stroke="#C8A253" stroke-width="0.65" stroke-opacity="0.45"/>'
        '<path fill="#FAF7F2" d="M14.5 18 H29 V23.2 H26.8 V21.4 H21.2 V28.5 H26.6 V31.9 H21.2 V39.6 H27.2 V37.6 H29.4 V43 H14.5 V40.1 H17 V20.9 H14.5 Z"/>'
        '<path fill="#FAF7F2" d="M32.8 18 H40.4 V20.9 H38.4 V29.6 L44.9 20.9 H43 V18 H50 V20.9 H48.2 L42 29.3 L48.7 40.1 H50.3 V43 H43 V40.1 H44.5 L39.3 31.6 L38.4 32.8 V40.1 H40.4 V43 H32.8 V40.1 H34.6 V20.9 H32.8 Z"/>'
        '<line x1="17" y1="49" x2="27" y2="49" stroke="#C8A253" stroke-width="1.3" stroke-linecap="round" stroke-opacity="0.85"/>'
        '<polygon points="32,46.4 34.8,49 32,51.6 29.2,49" fill="#D4AF61"/>'
        '<line x1="37" y1="49" x2="47" y2="49" stroke="#C8A253" stroke-width="1.3" stroke-linecap="round" stroke-opacity="0.85"/>'
        "</svg>"
    )


_DASHBOARD_TEMPLATE = """<!DOCTYPE html>
<html lang="en" class="h-full">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>EKIP — Enterprise Knowledge Intelligence Platform</title>
  <meta name="theme-color" content="#1B4332">
  <link rel="icon" type="image/svg+xml" href="/static/favicon.svg">
  <link rel="icon" type="image/png" sizes="32x32" href="/static/favicon-32x32.png">
  <link rel="shortcut icon" href="/favicon.ico">
  <link rel="apple-touch-icon" sizes="180x180" href="/static/apple-touch-icon.png">
  <link rel="stylesheet" href="/static/css/dashboard.css">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;0,6..72,700;1,6..72,400&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css" integrity="sha512-iecdLmaskl7CVkqkXNQ/ZH/XLlvWZOJyj7Yy7tcenmpD1ypASozpmT/E0iPtmFIB46ZmdtAc9eNBvH0H/ZpiBw==" crossorigin="anonymous" referrerpolicy="no-referrer">
</head>
<body class="h-full bg-heritage-ivory text-heritage-ink font-sans flex flex-col antialiased selection:bg-brand-100 selection:text-brand-700">

  <!-- TOP APP MASTHEAD -->
  <header class="bg-heritage-card/95 backdrop-blur-md border-t-2 border-t-heritage-gold border-b border-heritage-sand sticky top-0 z-40 px-3.5 sm:px-6 py-2.5 sm:py-3 flex items-center justify-between shadow-sm">
    <!-- EK HALLMARK STAMP + WORDMARK -->
    <div class="flex items-center space-x-2.5 sm:space-x-3.5">
      __EK_HALLMARK_HEADER__
      <div>
        <div class="flex items-center gap-2">
          <h1 class="font-serif text-lg sm:text-xl font-semibold tracking-tight text-heritage-ink leading-none">EKIP</h1>
          <span class="text-[9px] sm:text-[11px] font-semibold px-1.5 sm:px-2 py-0.5 rounded-full bg-heritage-cream text-heritage-brass border border-heritage-gold/50 font-mono tracking-wide whitespace-nowrap shrink-0">Enterprise RAG</span>
        </div>
        <p class="hidden sm:block text-[11px] font-medium text-heritage-muted mt-0.5">Multi-Tenant Knowledge Intelligence Platform</p>
      </div>
    </div>

    <!-- NAVIGATION SEGMENTED CONTROLS (DESKTOP) -->
    <nav class="hidden md:flex bg-heritage-parchment/85 p-1 rounded-xl border border-heritage-sand">
      <button onclick="switchTab('chat')" id="tab-btn-chat" class="tab-btn px-4 py-1.5 text-xs font-semibold rounded-lg transition-colors duration-75 bg-heritage-card text-heritage-ink border border-heritage-sand shadow-sm flex items-center gap-2">
        <i class="fa-solid fa-message text-brand-600"></i> RAG Chat Assistant
      </button>
      <button onclick="switchTab('documents')" id="tab-btn-documents" class="tab-btn px-4 py-1.5 text-xs font-semibold rounded-lg transition-colors duration-75 text-heritage-muted border border-transparent hover:text-heritage-ink hover:bg-heritage-card/60 flex items-center gap-2">
        <i class="fa-solid fa-layer-group text-heritage-brass"></i> Knowledge Ingestion & Queue
      </button>
      <button onclick="switchTab('analytics')" id="tab-btn-analytics" class="tab-btn px-4 py-1.5 text-xs font-semibold rounded-lg transition-colors duration-75 text-heritage-muted border border-transparent hover:text-heritage-ink hover:bg-heritage-card/60 flex items-center gap-2">
        <i class="fa-solid fa-chart-simple text-heritage-brass"></i> System Telemetry & Observability
      </button>
    </nav>

    <!-- AUTHENTICATION STATUS -->
    <div class="flex items-center space-x-2 sm:space-x-3">
      <div id="user-pill" class="hidden items-center gap-1.5 sm:gap-2.5 bg-heritage-parchment border border-heritage-sand px-2 sm:px-3 py-1.5 rounded-xl text-xs">
        <span class="w-2 h-2 rounded-full bg-brand-500 animate-pulse shrink-0"></span>
        <span id="tenant-display" class="font-bold text-heritage-ink truncate max-w-[56px] sm:max-w-[140px]">Acme Corp</span>
        <span id="role-badge" class="px-1.5 sm:px-2 py-0.5 rounded-md text-[9px] sm:text-[10px] bg-heritage-cream text-heritage-brass border border-heritage-gold/40 font-bold font-mono">admin</span>
        <button onclick="logout()" class="text-heritage-muted hover:text-rose-700 ml-1 transition" title="Sign Out">
          <i class="fa-solid fa-arrow-right-from-bracket"></i>
        </button>
      </div>

      <button id="login-modal-btn" onclick="openAuthModal()" class="px-3.5 sm:px-4 py-1.5 sm:py-2 rounded-xl bg-brand-600 hover:bg-brand-700 text-xs font-bold text-heritage-ivory border border-heritage-gold/40 shadow-sm transition flex items-center gap-1.5 sm:gap-2">
        <i class="fa-solid fa-lock text-[10px] text-heritage-gold"></i> <span class="hidden sm:inline">Sign In / Register</span><span class="sm:hidden">Sign In</span>
      </button>
    </div>
  </header>

  <!-- WORKSPACE VIEWPORT -->
  <main class="flex-1 flex overflow-hidden">

    <!-- ========================================== -->
    <!-- TAB 1: RAG CHAT ASSISTANT -->
    <!-- ========================================== -->
    <section id="view-chat" class="flex-1 flex flex-col overflow-hidden relative heritage-paper-bg">

      <!-- EDITORIAL DOSSIER SUBHEADER -->
      <div class="bg-heritage-card/90 backdrop-blur-sm border-b border-heritage-sand px-4 py-2.5 flex items-center justify-between sticky top-0 z-30">
        <div class="relative">
          <!-- COLLECTION & PIPELINE PILL BUTTON -->
          <button id="chatgpt-dropdown-btn" type="button" onclick="toggleChatGPTDropdown()" class="flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-heritage-ivory hover:bg-heritage-parchment border border-heritage-sand text-xs font-bold text-heritage-ink transition active:scale-95 shadow-xs">
            <span class="w-2 h-2 rounded-full bg-brand-600"></span>
            <span id="chatgpt-pill-title" class="truncate max-w-[150px] sm:max-w-xs">Loading Collections...</span>
            <i id="chatgpt-dropdown-chevron" class="fa-solid fa-chevron-down text-[10px] text-heritage-muted transition-transform duration-200"></i>
          </button>

          <!-- BACKDROP TO CLOSE ON OUTSIDE CLICK -->
          <div id="chatgpt-dropdown-backdrop" onclick="toggleChatGPTDropdown(false)" class="hidden fixed inset-0 z-40 bg-stone-900/25 backdrop-blur-xs"></div>

          <!-- PIPELINE CONFIGURATION DOSSIER -->
          <div id="chatgpt-dropdown-menu" class="hidden absolute left-0 top-full mt-2 w-[calc(100vw-2rem)] sm:w-96 max-w-sm sm:max-w-md bg-heritage-card border border-heritage-sand rounded-2xl shadow-2xl z-50 p-4 sm:p-5 space-y-4 max-h-[82vh] overflow-y-auto custom-scrollbar">

            <div class="flex items-center justify-between pb-2.5 border-b border-heritage-sand/80">
              <span class="text-xs font-bold uppercase tracking-wider text-heritage-ink flex items-center gap-1.5 font-mono">
                <i class="fa-solid fa-sliders text-brand-600"></i> Pipeline Configuration
              </span>
              <button type="button" onclick="toggleChatGPTDropdown(false)" class="text-heritage-muted hover:text-heritage-ink p-1 text-xs">
                <i class="fa-solid fa-xmark text-sm"></i>
              </button>
            </div>

            <!-- 1. KNOWLEDGE COLLECTION -->
            <div>
              <label class="block text-[11px] font-bold uppercase tracking-wider text-heritage-muted mb-1.5">Knowledge Collection</label>
              <div class="relative">
                <select id="chat-collection-select" onchange="handleCollectionSelectChange()" class="w-full appearance-none bg-heritage-ivory border border-heritage-sand rounded-xl px-3.5 py-2.5 text-xs font-semibold text-heritage-ink focus:outline-none focus:ring-2 focus:ring-brand-500/20 focus:border-brand-600 transition">
                  <option value="">Loading collections...</option>
                </select>
                <div class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-3 text-heritage-muted">
                  <i class="fa-solid fa-chevron-down text-[10px]"></i>
                </div>
              </div>
              <p class="text-[11px] text-heritage-muted mt-1 font-medium">Scans isolated tenant partition only.</p>
            </div>

            <!-- 2. QUERY TRANSFORMATION -->
            <div>
              <label class="block text-[11px] font-bold uppercase tracking-wider text-heritage-muted mb-1.5">Query Transformation</label>
              <div class="relative">
                <select id="chat-strategy-select" class="w-full appearance-none bg-heritage-ivory border border-heritage-sand rounded-xl px-3.5 py-2.5 text-xs font-semibold text-heritage-ink focus:outline-none focus:ring-2 focus:ring-brand-500/20 focus:border-brand-600 transition">
                  <option value="none">Standard Hybrid RRF</option>
                  <option value="hyde">HyDE (Hypothetical Doc Embedding)</option>
                  <option value="expansion">Multi-Query Expansion</option>
                  <option value="rewrite">Query Rewriter</option>
                </select>
                <div class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-3 text-heritage-muted">
                  <i class="fa-solid fa-chevron-down text-[10px]"></i>
                </div>
              </div>
              <p class="text-[11px] text-heritage-muted mt-1 font-medium">Reformulates queries before vector retrieval.</p>
            </div>

            <!-- 3. PIPELINE SAFEGUARDS -->
            <div class="border-t border-heritage-sand/80 pt-3.5 space-y-2.5">
              <span class="block text-[11px] font-bold uppercase tracking-wider text-heritage-muted">Pipeline Safeguards</span>

              <label class="flex items-center justify-between p-2.5 rounded-xl bg-heritage-ivory border border-heritage-sand cursor-pointer hover:bg-heritage-parchment/70 transition">
                <span class="text-xs font-semibold text-heritage-ink">Real-Time Streaming (SSE)</span>
                <input type="checkbox" id="chat-stream-toggle" checked class="w-4 h-4 accent-brand-600 rounded border-heritage-sand focus:ring-brand-500">
              </label>

              <label class="flex items-center justify-between p-2.5 rounded-xl bg-heritage-ivory border border-heritage-sand cursor-pointer hover:bg-heritage-parchment/70 transition">
                <span class="text-xs font-semibold text-heritage-ink">Cross-Encoder Reranker</span>
                <input type="checkbox" id="chat-rerank-toggle" checked class="w-4 h-4 accent-brand-600 rounded border-heritage-sand focus:ring-brand-500">
              </label>

              <label class="flex items-center justify-between p-2.5 rounded-xl bg-heritage-ivory border border-heritage-sand cursor-pointer hover:bg-heritage-parchment/70 transition">
                <span class="text-xs font-semibold text-heritage-ink">Context Compression</span>
                <input type="checkbox" id="chat-compress-toggle" checked class="w-4 h-4 accent-brand-600 rounded border-heritage-sand focus:ring-brand-500">
              </label>
            </div>

            <!-- 4. PIPELINE METRICS & SPECS -->
            <div class="pt-3 text-[11px] space-y-1.5 bg-heritage-parchment/60 p-3.5 rounded-xl border border-heritage-sand">
              <div class="flex items-center justify-between text-heritage-muted">
                <span>Embeddings:</span>
                <span class="font-mono font-semibold text-heritage-ink">1024-d BAAI (CPU)</span>
              </div>
              <div class="flex items-center justify-between text-heritage-muted">
                <span>Semantic Cache:</span>
                <span class="font-mono font-semibold text-brand-600">Redis L1/L2 Active</span>
              </div>
              <div class="flex items-center justify-between text-heritage-muted">
                <span>Query Cost:</span>
                <span class="font-mono font-bold text-heritage-brass">$0.00 / query</span>
              </div>
            </div>

            <button type="button" onclick="toggleChatGPTDropdown(false)" class="w-full py-2.5 bg-brand-600 hover:bg-brand-700 text-heritage-ivory font-bold rounded-xl text-xs transition shadow-sm mt-2">
              Apply & Close
            </button>
          </div>
        </div>

        <!-- RIGHT ACTION BUTTON IN CHAT HEADER -->
        <div class="flex items-center gap-1.5 sm:gap-2">
          <button type="button" onclick="clearChatMessages()" class="px-2.5 py-1 text-heritage-muted hover:text-heritage-ink hover:bg-heritage-parchment rounded-lg transition text-xs font-medium flex items-center gap-1.5" title="Clear Chat History">
            <i class="fa-solid fa-trash-can text-[11px]"></i>
            <span class="hidden sm:inline">Clear Chat</span>
          </button>
        </div>
      </div>

      <!-- CHAT THREAD CANVAS -->
      <div class="flex-1 flex flex-col overflow-hidden">
        <div id="chat-messages" class="flex-1 overflow-y-auto p-3.5 sm:p-6 md:p-8 space-y-4 sm:space-y-6 custom-scrollbar">
          <!-- WELCOME MESSAGE CARD WITH EK HALLMARK -->
          <div class="flex gap-2.5 sm:gap-4 text-sm max-w-3xl">
            __EK_HALLMARK_AVATAR__
            <div class="bg-heritage-card border border-heritage-sand rounded-2xl p-4 sm:p-6 text-heritage-ink space-y-3 shadow-sm max-w-[92%] sm:max-w-full">
              <div class="flex flex-wrap items-center justify-between gap-2 pb-2 border-b border-heritage-sand/70">
                <p class="font-serif font-semibold text-heritage-ink text-sm sm:text-base">Welcome to the Enterprise Knowledge Assistant</p>
                <span class="text-[10px] font-mono font-semibold uppercase tracking-wider px-2 py-0.5 rounded bg-heritage-cream text-heritage-brass border border-heritage-gold/40">Citation Verified</span>
              </div>
              <p class="text-xs sm:text-[13px] text-heritage-muted leading-relaxed font-normal">
                I synthesize answers grounded strictly in your indexed knowledge archives. Every factual claim is anchored with numbered source citations <span class="font-mono font-bold text-brand-700 bg-brand-50 px-1.5 py-0.5 rounded border border-brand-200">[1]</span> and audited by RAG Triad guardrails to prevent unverified claims.
              </p>
              <div class="flex flex-wrap gap-2 pt-1 text-[10px] font-mono text-heritage-muted">
                <span class="px-2 py-1 rounded-md bg-heritage-ivory border border-heritage-sand">Hybrid RRF + Reranker</span>
                <span class="px-2 py-1 rounded-md bg-heritage-ivory border border-heritage-sand">Abstention Gatekeeper</span>
                <span class="px-2 py-1 rounded-md bg-heritage-ivory border border-heritage-sand">Tenant Isolated</span>
              </div>
            </div>
          </div>
        </div>

        <!-- FLOATING PROMPT INPUT CAPSULE (WITH MOBILE SAFE AREA PADDING) -->
        <div class="p-3 sm:p-4 md:p-6 pb-20 md:pb-6 bg-gradient-to-t from-heritage-ivory via-heritage-ivory/95 to-transparent">
          <form onsubmit="handleSendQuery(event)" class="max-w-4xl mx-auto flex gap-2 sm:gap-3 bg-heritage-card border border-heritage-sand rounded-2xl p-1.5 shadow-lg focus-within:ring-2 focus-within:ring-brand-500/20 focus-within:border-brand-600 transition">
            <input type="text" id="chat-input" placeholder="Ask a question about your knowledge archive..."
                   class="flex-1 bg-transparent px-3 sm:px-4 py-2 sm:py-2.5 text-xs sm:text-sm font-medium text-heritage-ink placeholder-stone-400 focus:outline-none">
            <button type="submit" id="send-btn" class="px-3.5 sm:px-5 py-2 sm:py-2.5 rounded-xl bg-brand-600 hover:bg-brand-700 text-heritage-ivory text-xs font-bold shadow-sm transition flex items-center gap-1.5 sm:gap-2 shrink-0">
              <span class="hidden sm:inline">Send</span> <i class="fa-solid fa-arrow-up text-[10px] text-heritage-gold"></i>
            </button>
          </form>
        </div>
      </div>
    </section>

    <!-- ========================================== -->
    <!-- TAB 2: DOCUMENTS & INGESTION QUEUE -->
    <!-- ========================================== -->
    <section id="view-documents" class="hidden flex-1 overflow-y-auto p-4 sm:p-6 md:p-8 pb-20 md:pb-8 bg-heritage-ivory custom-scrollbar">
      <div class="max-w-6xl mx-auto space-y-6 sm:space-y-8">
        <!-- HEADER & ACTIONS -->
        <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-3 pb-4 border-b border-heritage-sand">
          <div>
            <span class="text-[10px] font-mono font-bold uppercase tracking-[0.16em] text-heritage-brass">Archive Management</span>
            <h2 class="font-serif text-xl sm:text-2xl font-semibold text-heritage-ink mt-0.5">Knowledge Ingestion & Queue</h2>
            <p class="text-xs text-heritage-muted font-medium mt-0.5">Upload enterprise documents into isolated collections with structural chunking and async background queues.</p>
          </div>
          <button id="new-collection-btn" type="button" onclick="openCreateCollectionModal()" class="relative z-10 cursor-pointer self-start sm:self-auto px-4 py-2 rounded-xl bg-brand-600 hover:bg-brand-700 text-xs font-bold text-heritage-ivory border border-heritage-gold/40 shadow-sm flex items-center gap-2 transition">
            <i class="fa-solid fa-plus text-[10px] text-heritage-gold pointer-events-none"></i><span class="pointer-events-none">New Collection</span>
          </button>
        </div>

        <!-- UPLOAD SECTION -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div class="md:col-span-2 bg-heritage-card border border-heritage-sand rounded-2xl p-6 shadow-sm">
            <h3 class="text-xs font-mono font-bold text-heritage-ink uppercase tracking-wider mb-4 flex items-center gap-2">
              <i class="fa-solid fa-cloud-arrow-up text-brand-600"></i> Document Dropzone
            </h3>

            <form id="upload-form" onsubmit="handleUploadDocument(event)" class="space-y-4">
              <div>
                <label class="block text-xs font-semibold text-heritage-muted mb-1.5">Target Collection</label>
                <div class="relative">
                  <select id="upload-collection-select" required class="w-full appearance-none bg-heritage-ivory border border-heritage-sand rounded-xl px-3.5 py-2.5 text-xs font-semibold text-heritage-ink focus:outline-none focus:border-brand-600">
                    <option value="">Select a collection...</option>
                  </select>
                  <div class="pointer-events-none absolute inset-y-0 right-0 flex items-center px-3 text-heritage-muted">
                    <i class="fa-solid fa-chevron-down text-[10px]"></i>
                  </div>
                </div>
              </div>

              <!-- DRAG DROP CONTAINER -->
              <div id="drop-area" class="border-2 border-dashed border-heritage-sand hover:border-brand-500 rounded-2xl p-8 text-center cursor-pointer transition bg-heritage-ivory/80 group"
                   onclick="document.getElementById('file-input').click()">
                <input type="file" id="file-input" class="hidden" accept=".pdf,.md,.txt">
                <div class="w-12 h-12 rounded-2xl bg-heritage-card border border-heritage-sand shadow-sm flex items-center justify-center mx-auto mb-3 group-hover:scale-105 transition">
                  <i class="fa-solid fa-file-pdf text-xl text-brand-600"></i>
                </div>
                <p id="file-chosen-text" class="text-xs text-heritage-ink font-bold">Click to browse or drag and drop files here</p>
                <p class="text-[11px] text-heritage-muted mt-1">Supports Markdown (.md), PDF (.pdf), Text (.txt) up to 50 MB</p>
              </div>

              <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pt-2">
                <label class="flex items-center gap-2.5 text-xs text-heritage-muted font-medium cursor-pointer">
                  <input type="checkbox" id="upload-async-toggle" checked class="w-4 h-4 accent-brand-600 rounded border-heritage-sand shrink-0">
                  <span>Asynchronous Background Task Queue (Redis)</span>
                </label>
                <button type="submit" id="upload-submit-btn" class="w-full sm:w-auto px-5 py-2.5 rounded-xl bg-brand-600 hover:bg-brand-700 text-xs font-bold text-heritage-ivory shadow-sm transition">
                  Ingest Document
                </button>
              </div>
            </form>
          </div>

          <!-- ACTIVE TASK MONITOR -->
          <div class="bg-heritage-card border border-heritage-sand rounded-2xl p-6 shadow-sm flex flex-col justify-between">
            <div>
              <h3 class="text-xs font-mono font-bold text-heritage-ink uppercase tracking-wider mb-2 flex items-center gap-2">
                <i class="fa-solid fa-bolt text-heritage-brass"></i> Active Task Worker
              </h3>
              <p class="text-xs text-heritage-muted font-medium mb-4">Background task status and stage execution.</p>

              <div id="active-job-box" class="hidden bg-heritage-ivory border border-heritage-sand rounded-xl p-4 space-y-3">
                <div class="flex items-center justify-between text-xs font-bold">
                  <span class="text-heritage-ink truncate max-w-[160px]" id="job-doc-name">Document</span>
                  <span id="job-status-pill" class="px-2 py-0.5 rounded-full text-[10px] font-mono font-bold bg-heritage-cream text-heritage-brass border border-heritage-gold/50">queued</span>
                </div>
                <div class="w-full bg-heritage-parchment rounded-full h-2 overflow-hidden">
                  <div id="job-progress-bar" class="bg-brand-600 h-2 transition-all duration-300 rounded-full" style="width: 0%"></div>
                </div>
                <div class="flex justify-between text-[11px] font-semibold text-heritage-muted">
                  <span id="job-stage-text">Stage: queued</span>
                  <span id="job-progress-text" class="font-mono">0%</span>
                </div>
              </div>

              <div id="no-active-job" class="text-center py-10 text-heritage-muted text-xs font-medium">
                No active ingestion tasks running.
              </div>
            </div>

            <div class="text-[11px] text-heritage-muted pt-4 border-t border-heritage-sand/80 flex items-center gap-1.5 font-medium">
              <i class="fa-solid fa-circle-check text-brand-500"></i>
              <span>Worker Daemon Active on Redis Port 6379</span>
            </div>
          </div>
        </div>

        <!-- REPOSITORY TABLE -->
        <div class="bg-heritage-card border border-heritage-sand rounded-2xl overflow-hidden shadow-sm">
          <div class="px-6 py-4 border-b border-heritage-sand flex items-center justify-between">
            <h3 class="text-xs font-mono font-bold uppercase tracking-wider text-heritage-ink">Document Repository</h3>
            <button onclick="loadDocumentsList()" class="text-xs font-semibold text-brand-600 hover:text-brand-700 flex items-center gap-1.5">
              <i class="fa-solid fa-rotate-right text-[11px]"></i> Refresh
            </button>
          </div>
          <div class="overflow-x-auto">
            <table class="w-full text-left text-xs">
              <thead class="bg-heritage-parchment/80 text-heritage-muted uppercase tracking-wider font-bold border-b border-heritage-sand">
                <tr>
                  <th class="px-6 py-3.5">Document Title</th>
                  <th class="px-6 py-3.5">MIME Type</th>
                  <th class="px-6 py-3.5">Content Hash</th>
                  <th class="px-6 py-3.5">Status</th>
                  <th class="px-6 py-3.5">Created</th>
                </tr>
              </thead>
              <tbody id="documents-table-body" class="divide-y divide-heritage-sand/70 text-heritage-ink font-medium">
                <tr><td colspan="5" class="px-6 py-8 text-center text-heritage-muted">Loading documents...</td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </section>

    <!-- ========================================== -->
    <!-- TAB 3: ANALYTICS & OBSERVABILITY -->
    <!-- ========================================== -->
    <section id="view-analytics" class="hidden flex-1 overflow-y-auto p-4 sm:p-6 md:p-8 pb-20 md:pb-8 bg-heritage-ivory custom-scrollbar">
      <div class="max-w-6xl mx-auto space-y-6 sm:space-y-8">
        <div class="flex flex-col sm:flex-row sm:items-end justify-between gap-3 pb-4 border-b border-heritage-sand">
          <div>
            <span class="text-[10px] font-mono font-bold uppercase tracking-[0.16em] text-heritage-brass">Observability Ledger</span>
            <h2 class="font-serif text-xl sm:text-2xl font-semibold text-heritage-ink mt-0.5">System Telemetry & Quality Overview</h2>
            <p class="text-xs text-heritage-muted font-medium mt-0.5">Real-time telemetry, cache hit efficiency, LLM costs, and RAG Triad quality metrics.</p>
          </div>
          <button onclick="loadAnalyticsOverview()" class="self-start sm:self-auto px-4 py-2 rounded-xl bg-heritage-card hover:bg-heritage-parchment text-xs font-bold text-heritage-ink border border-heritage-sand shadow-sm flex items-center gap-2 transition">
            <i class="fa-solid fa-rotate text-[10px] text-brand-600"></i> Refresh Telemetry
          </button>
        </div>

        <!-- 6 KPI CARDS -->
        <div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-6 gap-4">
          <div class="bg-heritage-card border border-heritage-sand border-t-2 border-t-brand-600 rounded-2xl p-4 shadow-sm">
            <span class="text-[10px] font-mono font-bold text-heritage-muted uppercase tracking-wider">Total Queries</span>
            <p id="kpi-queries" class="text-2xl font-extrabold text-heritage-ink mt-1.5 font-mono tabular-nums">0</p>
          </div>
          <div class="bg-heritage-card border border-heritage-sand border-t-2 border-t-brand-500 rounded-2xl p-4 shadow-sm">
            <span class="text-[10px] font-mono font-bold text-heritage-muted uppercase tracking-wider">Cache Hit Rate</span>
            <p id="kpi-cache-rate" class="text-2xl font-extrabold text-brand-600 mt-1.5 font-mono tabular-nums">0.0%</p>
          </div>
          <div class="bg-heritage-card border border-heritage-sand border-t-2 border-t-heritage-gold rounded-2xl p-4 shadow-sm">
            <span class="text-[10px] font-mono font-bold text-heritage-muted uppercase tracking-wider">Average Latency</span>
            <p id="kpi-latency" class="text-2xl font-extrabold text-heritage-ink mt-1.5 font-mono tabular-nums">0 ms</p>
          </div>
          <div class="bg-heritage-card border border-heritage-sand border-t-2 border-t-brand-600 rounded-2xl p-4 shadow-sm">
            <span class="text-[10px] font-mono font-bold text-heritage-muted uppercase tracking-wider">Total Cost</span>
            <p id="kpi-cost" class="text-2xl font-extrabold text-brand-600 mt-1.5 font-mono tabular-nums">$0.0000</p>
          </div>
          <div class="bg-heritage-card border border-heritage-sand border-t-2 border-t-heritage-brass rounded-2xl p-4 shadow-sm">
            <span class="text-[10px] font-mono font-bold text-heritage-muted uppercase tracking-wider">Hallucination Rate</span>
            <p id="kpi-hallucination" class="text-2xl font-extrabold text-heritage-brass mt-1.5 font-mono tabular-nums">0.0%</p>
          </div>
          <div class="bg-heritage-card border border-heritage-sand border-t-2 border-t-brand-500 rounded-2xl p-4 shadow-sm">
            <span class="text-[10px] font-mono font-bold text-heritage-muted uppercase tracking-wider">User Satisfaction</span>
            <p id="kpi-satisfaction" class="text-2xl font-extrabold text-brand-700 mt-1.5 font-mono tabular-nums">100%</p>
          </div>
        </div>

        <!-- RAG TRIAD QUALITY AUDIT -->
        <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
          <div class="bg-heritage-card border border-heritage-sand rounded-2xl p-6 shadow-sm">
            <div class="flex items-center justify-between mb-3">
              <span class="text-xs font-bold text-heritage-ink">Groundedness (Faithfulness)</span>
              <span id="score-groundedness" class="text-sm font-extrabold text-brand-600 font-mono">1.00</span>
            </div>
            <div class="w-full bg-heritage-parchment rounded-full h-2 mb-3 overflow-hidden">
              <div id="bar-groundedness" class="bg-brand-600 h-2 rounded-full" style="width: 100%"></div>
            </div>
            <p class="text-[11px] text-heritage-muted font-medium">Verifies that claims in the answer are strictly supported by retrieved context.</p>
          </div>

          <div class="bg-heritage-card border border-heritage-sand rounded-2xl p-6 shadow-sm">
            <div class="flex items-center justify-between mb-3">
              <span class="text-xs font-bold text-heritage-ink">Context Relevance</span>
              <span id="score-context" class="text-sm font-extrabold text-brand-500 font-mono">1.00</span>
            </div>
            <div class="w-full bg-heritage-parchment rounded-full h-2 mb-3 overflow-hidden">
              <div id="bar-context" class="bg-brand-500 h-2 rounded-full" style="width: 100%"></div>
            </div>
            <p class="text-[11px] text-heritage-muted font-medium">Measures lexical & semantic alignment between user question and chunks.</p>
          </div>

          <div class="bg-heritage-card border border-heritage-sand rounded-2xl p-6 shadow-sm">
            <div class="flex items-center justify-between mb-3">
              <span class="text-xs font-bold text-heritage-ink">Answer Relevance</span>
              <span id="score-answer" class="text-sm font-extrabold text-heritage-brass font-mono">1.00</span>
            </div>
            <div class="w-full bg-heritage-parchment rounded-full h-2 mb-3 overflow-hidden">
              <div id="bar-answer" class="bg-heritage-gold h-2 rounded-full" style="width: 100%"></div>
            </div>
            <p class="text-[11px] text-heritage-muted font-medium">Ensures the generated answer directly addresses the user query.</p>
          </div>
        </div>

        <!-- MODEL CONSUMPTION TABLE -->
        <div class="bg-heritage-card border border-heritage-sand rounded-2xl p-6 shadow-sm">
          <h3 class="text-xs font-mono font-bold uppercase tracking-wider text-heritage-ink mb-4">Model Cost & Distribution Breakdown</h3>
          <div class="overflow-x-auto">
            <table class="w-full text-left text-xs">
              <thead class="bg-heritage-parchment/80 text-heritage-muted uppercase tracking-wider font-bold border-b border-heritage-sand">
                <tr>
                  <th class="px-6 py-3.5">Model / Source</th>
                  <th class="px-6 py-3.5">Executions</th>
                  <th class="px-6 py-3.5">Cumulative Cost</th>
                  <th class="px-6 py-3.5">Efficiency</th>
                </tr>
              </thead>
              <tbody id="models-table-body" class="divide-y divide-heritage-sand/70 text-heritage-ink font-medium">
                <tr><td colspan="4" class="px-6 py-6 text-center text-heritage-muted">No query data recorded yet</td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </section>

  </main>

  <!-- ========================================== -->
  <!-- MODALS -->
  <!-- ========================================== -->
  <!-- AUTH MODAL -->
  <div id="auth-modal" onclick="if (event.target === this) closeAuthModal()" class="fixed inset-0 bg-stone-900/45 backdrop-blur-sm z-50 hidden items-center justify-center p-4">
    <div class="bg-heritage-card border border-heritage-sand border-t-4 border-t-heritage-gold rounded-2xl p-6 w-full max-w-md shadow-2xl space-y-4">
      <div class="flex items-center justify-between">
        <div class="flex items-center gap-2.5">
          __EK_HALLMARK_MODAL__
          <h3 class="font-serif text-lg font-semibold text-heritage-ink">Enterprise Authentication</h3>
        </div>
        <button onclick="closeAuthModal()" class="text-heritage-muted hover:text-heritage-ink text-sm"><i class="fa-solid fa-xmark"></i></button>
      </div>

      <div class="flex border-b border-heritage-sand text-xs font-bold">
        <button id="auth-tab-login" onclick="setAuthMode('login')" class="flex-1 py-2 text-brand-600 border-b-2 border-brand-600">Login</button>
        <button id="auth-tab-register" onclick="setAuthMode('register')" class="flex-1 py-2 text-heritage-muted">Register Tenant</button>
      </div>

      <form id="auth-form" onsubmit="handleAuthSubmit(event)" class="space-y-3.5 text-xs font-medium">
        <div id="tenant-field" class="hidden">
          <label class="block text-heritage-muted mb-1">Tenant Organization Name</label>
          <input type="text" id="auth-tenant" autocomplete="organization" placeholder="Acme Corporation" class="w-full bg-heritage-ivory border border-heritage-sand rounded-xl px-3.5 py-2.5 text-heritage-ink focus:outline-none focus:border-brand-600">
        </div>
        <div>
          <label class="block text-heritage-muted mb-1">Work Email</label>
          <input type="email" id="auth-email" autocomplete="email" required placeholder="admin@enterprise.com" class="w-full bg-heritage-ivory border border-heritage-sand rounded-xl px-3.5 py-2.5 text-heritage-ink focus:outline-none focus:border-brand-600">
        </div>
        <div>
          <label class="block text-heritage-muted mb-1">Password</label>
          <input type="password" id="auth-password" autocomplete="current-password" required placeholder="••••••••••••" class="w-full bg-heritage-ivory border border-heritage-sand rounded-xl px-3.5 py-2.5 text-heritage-ink focus:outline-none focus:border-brand-600">
        </div>

        <button type="submit" class="w-full py-3 rounded-xl bg-brand-600 hover:bg-brand-700 text-heritage-ivory font-bold shadow-sm transition mt-2">
          Authenticate
        </button>

        <button type="button" onclick="fillDemoCredentials()" class="w-full py-2.5 rounded-xl bg-heritage-parchment hover:bg-heritage-sand/70 text-heritage-ink border border-heritage-sand font-bold transition">
          ⚡ Auto-Create Demo Admin
        </button>
      </form>
    </div>
  </div>

  <!-- CREATE COLLECTION MODAL -->
  <div id="collection-modal" onclick="if (event.target === this) closeCreateCollectionModal()" class="fixed inset-0 bg-stone-900/45 backdrop-blur-sm z-50 hidden items-center justify-center p-4">
    <div class="bg-heritage-card border border-heritage-sand border-t-4 border-t-heritage-gold rounded-2xl p-6 w-full max-w-sm shadow-2xl space-y-4">
      <div class="flex items-center justify-between">
        <h3 class="font-serif text-lg font-semibold text-heritage-ink">Create Knowledge Collection</h3>
        <button onclick="closeCreateCollectionModal()" class="text-heritage-muted hover:text-heritage-ink"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <form onsubmit="handleCreateCollection(event)" class="space-y-3.5 text-xs font-semibold">
        <div>
          <label class="block text-heritage-muted mb-1">Collection Name</label>
          <input type="text" id="new-collection-name" required placeholder="e.g. Engineering Handbook" class="w-full bg-heritage-ivory border border-heritage-sand rounded-xl px-3.5 py-2.5 text-heritage-ink focus:outline-none focus:border-brand-600">
        </div>
        <button type="submit" class="w-full py-2.5 rounded-xl bg-brand-600 hover:bg-brand-700 text-heritage-ivory font-bold shadow-sm transition">
          Create Collection
        </button>
      </form>
    </div>
  </div>

  <!-- FEEDBACK MODAL -->
  <div id="feedback-modal" onclick="if (event.target === this) closeFeedbackModal()" class="fixed inset-0 bg-stone-900/45 backdrop-blur-sm z-50 hidden items-center justify-center p-4">
    <div class="bg-heritage-card border border-heritage-sand border-t-4 border-t-heritage-gold rounded-2xl p-6 w-full max-w-sm shadow-2xl space-y-4">
      <div class="flex items-center justify-between">
        <h3 class="font-serif text-lg font-semibold text-heritage-ink">Response Feedback</h3>
        <button onclick="closeFeedbackModal()" class="text-heritage-muted hover:text-heritage-ink"><i class="fa-solid fa-xmark"></i></button>
      </div>
      <form onsubmit="handleSubmitFeedback(event)" class="space-y-3.5 text-xs font-medium">
        <input type="hidden" id="feedback-query-id">
        <input type="hidden" id="feedback-is-helpful">

        <div>
          <label class="block text-heritage-muted mb-1">Rating (1 to 5 Stars)</label>
          <select id="feedback-rating" class="w-full bg-heritage-ivory border border-heritage-sand rounded-xl px-3.5 py-2.5 text-heritage-ink font-semibold">
            <option value="5">⭐⭐⭐⭐⭐ Excellent (5)</option>
            <option value="4">⭐⭐⭐⭐ Good (4)</option>
            <option value="3">⭐⭐⭐ Neutral (3)</option>
            <option value="2">⭐⭐ Poor (2)</option>
            <option value="1">⭐ Inaccurate / Bad (1)</option>
          </select>
        </div>

        <div>
          <label class="block text-heritage-muted mb-1">Category</label>
          <select id="feedback-category" class="w-full bg-heritage-ivory border border-heritage-sand rounded-xl px-3.5 py-2.5 text-heritage-ink font-semibold">
            <option value="general">General Feedback</option>
            <option value="hallucination">Hallucination Detected</option>
            <option value="missing_info">Missing Key Information</option>
            <option value="incorrect_citation">Incorrect Citation</option>
            <option value="unhelpful">Unhelpful Response</option>
          </select>
        </div>

        <div>
          <label class="block text-heritage-muted mb-1">Comment (Optional)</label>
          <textarea id="feedback-comment" rows="3" placeholder="Tell us what could be improved..." class="w-full bg-heritage-ivory border border-heritage-sand rounded-xl px-3.5 py-2.5 text-heritage-ink"></textarea>
        </div>

        <button type="submit" class="w-full py-2.5 rounded-xl bg-brand-600 hover:bg-brand-700 text-heritage-ivory font-bold shadow-sm transition">
          Submit Feedback
        </button>
      </form>
    </div>
  </div>

  <!-- JAVASCRIPT LOGIC -->
  <script>
    let authToken = localStorage.getItem('ekip_token') || null;
    let authTenant = localStorage.getItem('ekip_tenant') || null;
    let authRole = localStorage.getItem('ekip_role') || null;
    let authMode = 'login';
    let pollingInterval = null;

    document.addEventListener('DOMContentLoaded', () => {
      checkAuthStatus();
      if (authToken) {
        loadCollections();
        loadDocumentsList();
        loadAnalyticsOverview();
      }
    });

    function checkAuthStatus() {
      const userPill = document.getElementById('user-pill');
      const loginBtn = document.getElementById('login-modal-btn');
      if (authToken) {
        userPill.classList.remove('hidden');
        userPill.classList.add('flex');
        loginBtn.classList.add('hidden');
        document.getElementById('tenant-display').innerText = authTenant || 'Enterprise';
        document.getElementById('role-badge').innerText = authRole || 'admin';
      } else {
        userPill.classList.add('hidden');
        userPill.classList.remove('flex');
        loginBtn.classList.remove('hidden');
      }
    }

    function switchTab(tabId) {
      if (typeof toggleChatGPTDropdown === 'function') {
        toggleChatGPTDropdown(false);
      }
      ['chat', 'documents', 'analytics'].forEach(tab => {
        const view = document.getElementById(`view-${tab}`);
        const btn = document.getElementById(`tab-btn-${tab}`);
        const mobileBtn = document.getElementById(`mobile-tab-btn-${tab}`);
        if (tab === tabId) {
          view.classList.remove('hidden');
          if (tab === 'chat') view.classList.add('flex');
          view.scrollTop = 0;
          if (btn) {
            btn.className = 'tab-btn px-4 py-1.5 text-xs font-semibold rounded-lg transition-colors duration-75 bg-heritage-card text-heritage-ink border border-heritage-sand shadow-sm flex items-center gap-2';
            const icon = btn.querySelector('i');
            if (icon) {
              icon.classList.remove('text-heritage-brass');
              icon.classList.add('text-brand-600');
            }
          }
          if (mobileBtn) mobileBtn.className = 'flex-1 flex flex-col items-center gap-1 text-[10px] font-bold text-brand-600 transition';
        } else {
          view.classList.add('hidden');
          view.classList.remove('flex');
          if (btn) {
            btn.className = 'tab-btn px-4 py-1.5 text-xs font-semibold rounded-lg transition-colors duration-75 text-heritage-muted border border-transparent hover:text-heritage-ink hover:bg-heritage-card/60 flex items-center gap-2';
            const icon = btn.querySelector('i');
            if (icon) {
              icon.classList.remove('text-brand-600');
              icon.classList.add('text-heritage-brass');
            }
          }
          if (mobileBtn) mobileBtn.className = 'flex-1 flex flex-col items-center gap-1 text-[10px] font-bold text-heritage-muted hover:text-heritage-ink transition';
        }
      });
      if (tabId === 'documents') loadDocumentsList();
      if (tabId === 'analytics') loadAnalyticsOverview();
    }

    // MOBILE SIDEBAR TOGGLE
    function toggleMobileSidebar() {
      const sidebar = document.getElementById('chat-sidebar');
      const backdrop = document.getElementById('mobile-sidebar-backdrop');
      if (!sidebar) return;
      const isClosed = sidebar.classList.contains('-translate-x-full');
      if (isClosed) {
        sidebar.classList.remove('-translate-x-full');
        sidebar.classList.add('translate-x-0');
        if (backdrop) backdrop.classList.remove('hidden');
      } else {
        sidebar.classList.add('-translate-x-full');
        sidebar.classList.remove('translate-x-0');
        if (backdrop) backdrop.classList.add('hidden');
      }
    }

    function updateMobileCollectionBadge() {
      const select = document.getElementById('chat-collection-select');
      const badge = document.getElementById('mobile-collection-badge');
      if (select && badge) {
        const text = select.options[select.selectedIndex]?.text || 'Select collection';
        badge.innerText = text;
      }
    }

    // DOSSIER DROPDOWN CONTROLS
    function toggleChatGPTDropdown(forceState = null) {
      const menu = document.getElementById('chatgpt-dropdown-menu');
      const backdrop = document.getElementById('chatgpt-dropdown-backdrop');
      const chevron = document.getElementById('chatgpt-dropdown-chevron');
      if (!menu) return;

      const isHidden = menu.classList.contains('hidden');
      const shouldOpen = forceState !== null ? forceState : isHidden;

      if (shouldOpen) {
        menu.classList.remove('hidden');
        if (backdrop) backdrop.classList.remove('hidden');
        if (chevron) chevron.classList.add('rotate-180');
      } else {
        menu.classList.add('hidden');
        if (backdrop) backdrop.classList.add('hidden');
        if (chevron) chevron.classList.remove('rotate-180');
      }
    }

    function handleCollectionSelectChange() {
      const select = document.getElementById('chat-collection-select');
      const pillTitle = document.getElementById('chatgpt-pill-title');
      if (select && pillTitle) {
        const text = select.options[select.selectedIndex]?.text || 'Select Collection';
        pillTitle.innerText = text;
      }
    }

    function clearChatMessages() {
      const feed = document.getElementById('chat-messages');
      if (feed) {
        feed.innerHTML = `
          <div class="flex gap-2.5 sm:gap-4 text-sm max-w-3xl">
            __EK_HALLMARK_AVATAR__
            <div class="bg-heritage-card border border-heritage-sand rounded-2xl p-4 sm:p-6 text-heritage-ink space-y-3 shadow-sm max-w-[92%] sm:max-w-full">
              <div class="flex flex-wrap items-center justify-between gap-2 pb-2 border-b border-heritage-sand/70">
                <p class="font-serif font-semibold text-heritage-ink text-sm sm:text-base">Welcome to the Enterprise Knowledge Assistant</p>
                <span class="text-[10px] font-mono font-semibold uppercase tracking-wider px-2 py-0.5 rounded bg-heritage-cream text-heritage-brass border border-heritage-gold/40">Citation Verified</span>
              </div>
              <p class="text-xs sm:text-[13px] text-heritage-muted leading-relaxed font-normal">
                I synthesize answers grounded strictly in your indexed knowledge archives. Every factual claim is anchored with numbered source citations <span class="font-mono font-bold text-brand-700 bg-brand-50 px-1.5 py-0.5 rounded border border-brand-200">[1]</span> and audited by RAG Triad guardrails to prevent unverified claims.
              </p>
            </div>
          </div>
        `;
      }
    }

    // AUTH FUNCTIONS
    function openAuthModal() {
      const modal = document.getElementById('auth-modal');
      if (!modal) return;
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }
    function closeAuthModal() {
      const modal = document.getElementById('auth-modal');
      if (!modal) return;
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }
    function setAuthMode(mode) {
      authMode = mode;
      const tenantField = document.getElementById('tenant-field');
      const loginTab = document.getElementById('auth-tab-login');
      const registerTab = document.getElementById('auth-tab-register');
      if (mode === 'register') {
        tenantField.classList.remove('hidden');
        registerTab.className = 'flex-1 py-2 text-brand-600 border-b-2 border-brand-600';
        loginTab.className = 'flex-1 py-2 text-heritage-muted';
      } else {
        tenantField.classList.add('hidden');
        loginTab.className = 'flex-1 py-2 text-brand-600 border-b-2 border-brand-600';
        registerTab.className = 'flex-1 py-2 text-heritage-muted';
      }
    }

    async function fillDemoCredentials() {
      const suffix = Math.random().toString(36).substring(2, 7);
      const email = `admin_${suffix}@enterprise.com`;
      const password = 'SecurePassword123!';
      const tenant = `Enterprise_${suffix}`;

      try {
        const res = await fetch('/api/v1/auth/register', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({ email, password, role: 'admin', tenant_name: tenant })
        });
        const loginRes = await fetch('/api/v1/auth/login', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({ email, password })
        });
        const loginData = await loginRes.json();
        saveAuthSession(loginData.access_token, tenant, 'admin');
        closeAuthModal();
        loadCollections();
      } catch (err) {
        alert('Auto-register failed: ' + err.message);
      }
    }

    async function handleAuthSubmit(e) {
      e.preventDefault();
      const email = document.getElementById('auth-email').value;
      const password = document.getElementById('auth-password').value;
      const tenant = document.getElementById('auth-tenant').value;

      try {
        if (authMode === 'register') {
          await fetch('/api/v1/auth/register', {
            method: 'POST',
            headers: {'Content-Type': 'application/json'},
            body: JSON.stringify({ email, password, role: 'admin', tenant_name: tenant || 'Enterprise' })
          });
        }
        const res = await fetch('/api/v1/auth/login', {
          method: 'POST',
          headers: {'Content-Type': 'application/json'},
          body: JSON.stringify({ email, password })
        });
        if (!res.ok) throw new Error('Invalid credentials');
        const data = await res.json();
        saveAuthSession(data.access_token, tenant || 'Enterprise', 'admin');
        closeAuthModal();
        loadCollections();
      } catch (err) {
        alert('Authentication failed: ' + err.message);
      }
    }

    function saveAuthSession(token, tenant, role) {
      authToken = token;
      authTenant = tenant;
      authRole = role;
      localStorage.setItem('ekip_token', token);
      localStorage.setItem('ekip_tenant', tenant);
      localStorage.setItem('ekip_role', role);
      checkAuthStatus();
    }

    function handleUnauthorized(message) {
      localStorage.removeItem('ekip_token');
      localStorage.removeItem('ekip_tenant');
      localStorage.removeItem('ekip_role');
      authToken = null;
      authTenant = null;
      authRole = null;
      checkAuthStatus();
      openAuthModal();
      if (message) {
        console.warn(message);
      }
    }

    function logout() {
      localStorage.clear();
      authToken = null;
      checkAuthStatus();
      location.reload();
    }

    // COLLECTIONS
    async function loadCollections() {
      if (!authToken) return;
      try {
        const res = await fetch('/api/v1/collections', {
          headers: { 'Authorization': `Bearer ${authToken}` }
        });
        if (res.status === 401) {
          handleUnauthorized('Session expired. Please sign in again.');
          return;
        }
        if (!res.ok) return;
        const collections = await res.json();
        if (!Array.isArray(collections)) return;
        const selects = [document.getElementById('chat-collection-select'), document.getElementById('upload-collection-select')];
        selects.forEach(select => {
          if (!select) return;
          select.innerHTML = collections.length === 0
            ? '<option value="">No collections found - please create one</option>'
            : collections.map(c => `<option value="${c.id}">${escapeHtml(c.name)}</option>`).join('');
        });
        handleCollectionSelectChange();
        const chatSel = document.getElementById('chat-collection-select');
        if (chatSel) chatSel.onchange = handleCollectionSelectChange;
      } catch (e) {
        console.error('Failed to load collections', e);
      }
    }

    function openCreateCollectionModal() {
      const modal = document.getElementById('collection-modal');
      if (!modal) return;
      modal.classList.remove('hidden');
      modal.classList.add('flex');
      const firstInput = modal.querySelector('input');
      if (firstInput) firstInput.focus();
    }
    function closeCreateCollectionModal() {
      const modal = document.getElementById('collection-modal');
      if (!modal) return;
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }

    async function handleCreateCollection(e) {
      e.preventDefault();
      const name = document.getElementById('new-collection-name').value.trim();
      if (!name) return;
      if (!authToken) {
        openAuthModal();
        return;
      }
      try {
        const res = await fetch('/api/v1/collections', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${authToken}` },
          body: JSON.stringify({ name })
        });
        if (res.status === 401) {
          handleUnauthorized('Session expired. Please sign in again.');
          return;
        }
        if (!res.ok) {
          const errData = await res.json().catch(() => ({}));
          throw new Error(errData.detail || 'Failed to create collection');
        }
        closeCreateCollectionModal();
        document.getElementById('new-collection-name').value = '';
        await loadCollections();
      } catch (err) {
        alert(err.message);
      }
    }

    // CHAT & STREAMING
    async function handleSendQuery(e) {
      e.preventDefault();
      const input = document.getElementById('chat-input');
      const query = input.value.trim();
      if (!query || !authToken) {
        if (!authToken) openAuthModal();
        return;
      }

      const collectionId = document.getElementById('chat-collection-select').value;
      if (!collectionId) {
        alert('Please create and select a knowledge collection first');
        return;
      }

      const strategy = document.getElementById('chat-strategy-select').value;
      const isStreaming = document.getElementById('chat-stream-toggle').checked;
      const rerank = document.getElementById('chat-rerank-toggle').checked;
      const compress = document.getElementById('chat-compress-toggle').checked;

      appendUserMessage(query);
      input.value = '';

      const assistantMessageId = 'msg-' + Math.random().toString(36).substring(2, 9);
      appendAssistantSkeleton(assistantMessageId);

      try {
        if (isStreaming) {
          const response = await fetch('/api/v1/query/stream', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${authToken}` },
            body: JSON.stringify({ query, collection_ids: [collectionId], query_transformation: strategy, rerank, compress_context: compress })
          });

          if (response.status === 401) {
            handleUnauthorized('Session expired. Please sign in again.');
            renderAssistantError(assistantMessageId, 'Session expired. Please sign in again.', 401);
            return;
          }
          if (!response.ok) {
            const errMsg = await extractApiErrorMessage(response);
            renderAssistantError(assistantMessageId, errMsg, response.status);
            return;
          }
          if (!response.body) {
            renderAssistantError(assistantMessageId, 'Streaming response body was unavailable.');
            return;
          }

          const reader = response.body.getReader();
          const decoder = new TextDecoder();
          let sseBuffer = '';
          let currentEvent = null;
          let answerText = '';
          let sources = [];
          let finalized = false;

          const processSseLine = (rawLine) => {
            const line = rawLine.replace(/\\r$/, '');
            if (line === '') {
              currentEvent = null;
              return;
            }
            if (line.startsWith('event:')) {
              currentEvent = line.slice(6).trim();
            } else if (line.startsWith('data:')) {
              const dataStr = line.slice(5).trim();
              if (currentEvent === 'sources') {
                try {
                  const parsed = JSON.parse(dataStr);
                  sources = Array.isArray(parsed) ? parsed : (Array.isArray(parsed && parsed.sources) ? parsed.sources : []);
                } catch (_) {}
              } else if (currentEvent === 'token') {
                let tokenText = dataStr;
                try {
                  const parsed = JSON.parse(dataStr);
                  if (parsed && parsed.text !== undefined) {
                    tokenText = parsed.text;
                  }
                } catch (_) {}
                answerText += tokenText;
                updateAssistantText(assistantMessageId, answerText);
              } else if (currentEvent === 'abstention') {
                let absData = {};
                try { absData = JSON.parse(dataStr) || {}; } catch (_) {}
                answerText = absData.message || 'I do not have enough information in the provided documents to answer this question.';
                finalized = true;
                finalizeAssistantMessage(assistantMessageId, answerText, [], {
                  abstained: true,
                  groundedness_score: null,
                  latency_ms: absData.latency_ms || 0
                });
              } else if (currentEvent === 'error') {
                let errData = {};
                try { errData = JSON.parse(dataStr) || {}; } catch (_) {}
                finalized = true;
                renderAssistantError(assistantMessageId, errData.detail || errData.message || dataStr || 'Streaming error occurred.');
              } else if (currentEvent === 'done') {
                try {
                  const doneMeta = JSON.parse(dataStr) || {};
                  const finalCitations = Array.isArray(doneMeta.citations) ? doneMeta.citations : sources;
                  finalized = true;
                  finalizeAssistantMessage(assistantMessageId, answerText, finalCitations, doneMeta);
                } catch (_) {}
              }
            }
          };

          while (true) {
            const { done, value } = await reader.read();
            if (value) {
              sseBuffer += decoder.decode(value, { stream: !done });
              const lines = sseBuffer.split('\\n');
              sseBuffer = done ? '' : (lines.pop() || '');
              for (const line of lines) {
                processSseLine(line);
              }
            }
            if (done) {
              sseBuffer += decoder.decode();
              if (sseBuffer.trim()) {
                for (const line of sseBuffer.split('\\n')) {
                  processSseLine(line);
                }
              }
              break;
            }
          }

          if (!finalized) {
            if (answerText) {
              finalizeAssistantMessage(assistantMessageId, answerText, sources, { citations: sources });
            } else {
              renderAssistantError(assistantMessageId, 'No response received from streaming server.');
            }
          }
        } else {
          const response = await fetch('/api/v1/query', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${authToken}` },
            body: JSON.stringify({ query, collection_ids: [collectionId], query_transformation: strategy, rerank, compress_context: compress })
          });
          if (response.status === 401) {
            handleUnauthorized('Session expired. Please sign in again.');
            renderAssistantError(assistantMessageId, 'Session expired. Please sign in again.', 401);
            return;
          }
          if (!response.ok) {
            const errMsg = await extractApiErrorMessage(response);
            renderAssistantError(assistantMessageId, errMsg, response.status);
            return;
          }
          const data = await response.json();
          finalizeAssistantMessage(assistantMessageId, data.answer || '', data.citations || [], data);
        }
      } catch (err) {
        renderAssistantError(assistantMessageId, 'Error executing RAG pipeline: ' + (err && err.message ? err.message : 'Network error'));
      }
    }

    function appendUserMessage(text) {
      const container = document.getElementById('chat-messages');
      const div = document.createElement('div');
      div.className = 'flex gap-2 sm:gap-3 text-sm max-w-3xl ml-auto justify-end';
      div.innerHTML = `
        <div class="bg-brand-600 border border-brand-700 rounded-2xl px-4 py-2.5 sm:px-5 sm:py-3 text-heritage-ivory max-w-[85%] sm:max-w-xl shadow-sm text-xs sm:text-sm">
          <p class="leading-relaxed font-medium">${escapeHtml(text)}</p>
        </div>
        <div class="w-8 h-8 sm:w-9 sm:h-9 rounded-xl bg-heritage-parchment border border-heritage-sand text-heritage-ink flex items-center justify-center shrink-0 font-bold text-xs">
          <i class="fa-solid fa-user text-xs"></i>
        </div>
      `;
      container.appendChild(div);
      container.scrollTop = container.scrollHeight;
    }

    function appendAssistantSkeleton(id) {
      const container = document.getElementById('chat-messages');
      const div = document.createElement('div');
      div.id = id;
      div.className = 'flex gap-2.5 sm:gap-4 text-sm max-w-3xl';
      div.innerHTML = `
        __EK_HALLMARK_AVATAR__
        <div class="bg-heritage-card border border-heritage-sand rounded-2xl p-5 text-heritage-ink space-y-3 flex-1 shadow-sm">
          <div class="assistant-content leading-relaxed text-xs font-medium text-heritage-muted streaming-pulse">
            <i class="fa-solid fa-circle-notch fa-spin mr-1.5 text-brand-600"></i> Searching verified archive sources...
          </div>
          <div class="assistant-meta hidden"></div>
        </div>
      `;
      container.appendChild(div);
      container.scrollTop = container.scrollHeight;
      return div;
    }

    async function extractApiErrorMessage(response) {
      const retryAfterHeader = response.headers.get('Retry-After');
      let detail = '';
      try {
        const text = await response.text();
        if (text) {
          try {
            const parsed = JSON.parse(text);
            detail = parsed.detail || parsed.message || text;
          } catch (_) {
            detail = text;
          }
        }
      } catch (_) {}

      if (response.status === 429) {
        const retrySec = retryAfterHeader ? parseInt(retryAfterHeader, 10) : NaN;
        if (!Number.isNaN(retrySec) && retrySec > 0) {
          return `Rate limit reached, try again in ${retrySec}s.`;
        }
        return detail || 'Rate limit reached, please try again shortly.';
      }
      return detail || `Request failed (HTTP ${response.status}).`;
    }

    function renderAssistantError(id, message, statusCode = null) {
      const box = document.getElementById(id);
      if (!box) return;
      const content = box.querySelector('.assistant-content');
      content.classList.remove('streaming-pulse');
      content.className = 'assistant-content leading-relaxed text-xs md:text-sm font-medium text-rose-800 bg-rose-50 border border-rose-200 rounded-xl p-3 flex items-start gap-2';
      const label = statusCode ? `HTTP ${statusCode}` : 'Error';
      content.innerHTML = `<i class="fa-solid fa-triangle-exclamation text-rose-500 mt-0.5 flex-shrink-0"></i><div><span class="font-bold">${escapeHtml(label)}:</span> <span>${escapeHtml(message)}</span></div>`;

      const metaDiv = box.querySelector('.assistant-meta');
      if (metaDiv) {
        metaDiv.innerHTML = '';
        metaDiv.classList.add('hidden');
      }
      document.getElementById('chat-messages').scrollTop = document.getElementById('chat-messages').scrollHeight;
    }

    function scrollToSourceCard(messageId, sourceId) {
      const card = document.getElementById(`source-${messageId}-${sourceId}`);
      if (!card) return;
      card.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
      if (card._highlightTimeout) clearTimeout(card._highlightTimeout);
      card.classList.add('ring-2', 'ring-brand-500', 'bg-brand-50', 'border-brand-500');
      card.classList.remove('bg-heritage-ivory', 'border-heritage-sand');
      card._highlightTimeout = setTimeout(() => {
        card.classList.remove('ring-2', 'ring-brand-500', 'bg-brand-50', 'border-brand-500');
        card.classList.add('bg-heritage-ivory', 'border-heritage-sand');
        card._highlightTimeout = null;
      }, 2000);
    }

    function updateAssistantText(id, text) {
      const box = document.getElementById(id);
      if (!box) return;
      const content = box.querySelector('.assistant-content');
      content.classList.remove('streaming-pulse');
      content.className = 'assistant-content leading-relaxed text-xs md:text-sm font-normal text-heritage-ink space-y-2';
      content.innerHTML = escapeHtml(text || '').replace(/\\[(\\d+)\\]/g, `<a href="#source-${id}-$1" data-citation-ref="$1" onclick="scrollToSourceCard('${id}', $1); return false;" class="citation-link inline-flex items-center px-1.5 py-0.5 mx-0.5 rounded-md bg-brand-50 hover:bg-brand-100 text-brand-700 font-mono text-[11px] font-bold border border-brand-200 underline decoration-brand-500/40 cursor-pointer transition">[$1]</a>`);
      document.getElementById('chat-messages').scrollTop = document.getElementById('chat-messages').scrollHeight;
    }

    function finalizeAssistantMessage(id, answer, citations, meta) {
      meta = meta || {};
      citations = Array.isArray(citations) ? citations : [];
      updateAssistantText(id, answer);
      const box = document.getElementById(id);
      if (!box) return;

      const metaDiv = box.querySelector('.assistant-meta');
      metaDiv.classList.remove('hidden');

      const queryId = meta.query_id || '';
      const isAbstained = Boolean(meta.abstained);
      const hasCitations = citations.length > 0;
      const hasGroundedScore = !isAbstained && hasCitations && typeof meta.groundedness_score === 'number' && !Number.isNaN(meta.groundedness_score);
      let groundednessBadge = '';
      if (isAbstained) {
        groundednessBadge = '<span data-groundedness-badge class="px-2 py-0.5 rounded-md bg-heritage-cream text-heritage-brass border border-heritage-gold/50 font-bold">Abstained</span>';
      } else if (hasGroundedScore) {
        groundednessBadge = `<span data-groundedness-badge class="px-2 py-0.5 rounded-md bg-brand-50 text-brand-700 border border-brand-200 font-bold">Grounded: ${(meta.groundedness_score * 100).toFixed(0)}%</span>`;
      } else {
        groundednessBadge = '<span data-groundedness-badge class="px-2 py-0.5 rounded-md bg-heritage-parchment text-heritage-muted border border-heritage-sand font-bold">Not applicable</span>';
      }

      const isHallucination = Boolean(meta.hallucination_warning) && !isAbstained;
      const isCached = Boolean(meta.cached);

      let citationsHtml = '';
      if (hasCitations) {
        citationsHtml = `
          <div class="border-t border-heritage-sand pt-3 mt-3">
            <span class="text-[10px] font-mono font-bold uppercase tracking-wider text-heritage-muted">Verified Sources (${citations.length})</span>
            <div class="space-y-2 mt-2">
              ${citations.map(c => `
                <div id="source-${id}-${c.source_id}" data-source-card="${c.source_id}" class="source-card text-[11px] bg-heritage-ivory border border-heritage-sand border-l-2 border-l-heritage-gold rounded-xl p-3 text-heritage-ink transition-all duration-300">
                  <div class="flex items-center justify-between text-brand-700 font-bold mb-1">
                    <span>[${c.source_id}] ${escapeHtml(c.section_path || 'Document')}</span>
                    <span class="text-[10px] text-heritage-muted font-mono">Score: ${c.relevance_score !== null && c.relevance_score !== undefined ? Number(c.relevance_score).toFixed(2) : '1.00'}</span>
                  </div>
                  <p class="text-heritage-muted italic font-normal">"${escapeHtml(c.snippet || '')}"</p>
                </div>
              `).join('')}
            </div>
          </div>
        `;
      }

      metaDiv.innerHTML = `
        <div class="flex flex-wrap items-center justify-between gap-2 border-t border-heritage-sand pt-3 text-[11px] font-semibold text-heritage-muted">
          <div class="flex flex-wrap items-center gap-1.5 sm:gap-2">
            ${groundednessBadge}
            ${isHallucination ? '<span class="px-2 py-0.5 rounded-md bg-amber-50 text-amber-800 border border-amber-200 font-bold">Hallucination Warning</span>' : ''}
            ${isCached ? '<span class="px-2 py-0.5 rounded-md bg-heritage-cream text-heritage-brass border border-heritage-gold/50 font-bold">Cache Hit</span>' : ''}
            <span class="font-mono text-[10px]">Latency: ${meta.latency_ms || 0}ms</span>
          </div>

          <div class="flex items-center gap-2 ml-auto">
            <span class="text-heritage-muted">Helpful?</span>
            <button onclick="openFeedbackModal('${escapeHtml(String(queryId))}', true)" class="hover:text-brand-600 px-1 py-0.5 transition" title="Thumbs Up"><i class="fa-regular fa-thumbs-up"></i></button>
            <button onclick="openFeedbackModal('${escapeHtml(String(queryId))}', false)" class="hover:text-rose-700 px-1 py-0.5 transition" title="Thumbs Down"><i class="fa-regular fa-thumbs-down"></i></button>
          </div>
        </div>
        ${citationsHtml}
      `;
    }

    // FEEDBACK HANDLING
    function openFeedbackModal(queryId, isHelpful) {
      document.getElementById('feedback-query-id').value = queryId;
      document.getElementById('feedback-is-helpful').value = isHelpful;
      const modal = document.getElementById('feedback-modal');
      if (!modal) return;
      modal.classList.remove('hidden');
      modal.classList.add('flex');
    }
    function closeFeedbackModal() {
      const modal = document.getElementById('feedback-modal');
      if (!modal) return;
      modal.classList.add('hidden');
      modal.classList.remove('flex');
    }

    async function handleSubmitFeedback(e) {
      e.preventDefault();
      const queryId = document.getElementById('feedback-query-id').value;
      const isHelpful = document.getElementById('feedback-is-helpful').value === 'true';
      const rating = parseInt(document.getElementById('feedback-rating').value);
      const category = document.getElementById('feedback-category').value;
      const comment = document.getElementById('feedback-comment').value;

      try {
        const res = await fetch('/api/v1/feedback', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${authToken}` },
          body: JSON.stringify({
            query_id: queryId,
            is_helpful: isHelpful,
            rating: rating,
            feedback_type: category,
            comment: comment || null
          })
        });
        if (!res.ok) throw new Error('Feedback submission failed');
        closeFeedbackModal();
        alert('Thank you! Your feedback has been recorded in the platform telemetry.');
        loadAnalyticsOverview();
      } catch (err) {
        alert(err.message);
      }
    }

    // DOCUMENT UPLOAD & BACKGROUND QUEUE
    document.getElementById('file-input').addEventListener('change', (e) => {
      const file = e.target.files[0];
      if (file) {
        document.getElementById('file-chosen-text').innerText = `Selected: ${file.name} (${(file.size / 1024).toFixed(1)} KB)`;
      }
    });

    async function handleUploadDocument(e) {
      e.preventDefault();
      const fileInput = document.getElementById('file-input');
      const file = fileInput.files[0];
      if (!file || !authToken) return;

      const collectionId = document.getElementById('upload-collection-select').value;
      const isAsync = document.getElementById('upload-async-toggle').checked;

      const formData = new FormData();
      formData.append('file', file);
      formData.append('collection_id', collectionId);
      formData.append('async_mode', isAsync.toString());

      const btn = document.getElementById('upload-submit-btn');
      btn.innerText = 'Uploading...';
      btn.disabled = true;

      try {
        const res = await fetch('/api/v1/documents/upload', {
          method: 'POST',
          headers: { 'Authorization': `Bearer ${authToken}` },
          body: formData
        });
        if (res.status === 401) {
          handleUnauthorized('Session expired. Please sign in again.');
          return;
        }
        if (!res.ok) {
          const errData = await res.json().catch(() => ({}));
          throw new Error(errData.detail || 'Upload failed');
        }
        const doc = await res.json();
        const jobId = res.headers.get('X-Job-ID');

        if (isAsync && jobId) {
          startJobPolling(jobId, file.name);
        } else {
          alert(`Document successfully indexed (${doc.status})!`);
          loadDocumentsList();
        }
      } catch (err) {
        alert('Upload failed: ' + err.message);
      } finally {
        btn.innerText = 'Ingest Document';
        btn.disabled = false;
        fileInput.value = '';
        document.getElementById('file-chosen-text').innerText = 'Click to browse or drag and drop files here';
      }
    }

    function startJobPolling(jobId, filename) {
      const activeBox = document.getElementById('active-job-box');
      const emptyBox = document.getElementById('no-active-job');
      activeBox.classList.remove('hidden');
      emptyBox.classList.add('hidden');

      document.getElementById('job-doc-name').innerText = filename;

      if (pollingInterval) clearInterval(pollingInterval);

      pollingInterval = setInterval(async () => {
        try {
          const res = await fetch(`/api/v1/documents/jobs/${jobId}`, {
            headers: { 'Authorization': `Bearer ${authToken}` }
          });
          if (!res.ok) return;
          const job = await res.json();

          document.getElementById('job-status-pill').innerText = job.status;
          document.getElementById('job-stage-text').innerText = `Stage: ${job.stage}`;
          document.getElementById('job-progress-text').innerText = `${job.progress}%`;
          document.getElementById('job-progress-bar').style.width = `${job.progress}%`;

          if (job.status === 'completed' || job.status === 'failed') {
            clearInterval(pollingInterval);
            pollingInterval = null;
            if (job.status === 'completed') {
              document.getElementById('job-status-pill').className = 'px-2 py-0.5 rounded-full text-[10px] font-mono font-bold bg-brand-50 text-brand-700 border border-brand-200';
            } else {
              document.getElementById('job-status-pill').className = 'px-2 py-0.5 rounded-full text-[10px] font-mono font-bold bg-rose-50 text-rose-700 border border-rose-200';
            }
            loadDocumentsList();
          }
        } catch (e) {
          console.error(e);
        }
      }, 1500);
    }

    async function loadDocumentsList() {
      if (!authToken) return;
      try {
        const res = await fetch('/api/v1/documents', {
          headers: { 'Authorization': `Bearer ${authToken}` }
        });
        if (res.status === 401) {
          handleUnauthorized('Session expired. Please sign in again.');
          return;
        }
        if (!res.ok) return;
        const docs = await res.json();
        if (!Array.isArray(docs)) return;
        const tbody = document.getElementById('documents-table-body');
        if (!tbody) return;
        if (docs.length === 0) {
          tbody.innerHTML = '<tr><td colspan="5" class="px-6 py-8 text-center text-heritage-muted font-medium">No documents ingested yet.</td></tr>';
          return;
        }
        tbody.innerHTML = docs.map(d => `
          <tr class="hover:bg-heritage-ivory/90 transition">
            <td class="px-6 py-3.5 font-bold text-heritage-ink flex items-center gap-2.5">
              <i class="fa-solid fa-file-lines text-brand-600"></i> ${escapeHtml(d.title)}
            </td>
            <td class="px-6 py-3.5 text-heritage-muted font-mono">${escapeHtml(d.mime_type)}</td>
            <td class="px-6 py-3.5 font-mono text-heritage-muted">${(d.content_hash || '').substring(0, 10)}...</td>
            <td class="px-6 py-3.5">
              <span class="px-2.5 py-0.5 rounded-full text-[10px] font-mono font-bold ${d.status === 'indexed' ? 'bg-brand-50 text-brand-700 border border-brand-200' : 'bg-heritage-cream text-heritage-brass border border-heritage-gold/50'}">${d.status}</span>
            </td>
            <td class="px-6 py-3.5 text-heritage-muted font-medium">${new Date(d.created_at).toLocaleDateString()}</td>
          </tr>
        `).join('');
      } catch (e) {
        console.error(e);
      }
    }

    // ANALYTICS OVERVIEW
    async function loadAnalyticsOverview() {
      if (!authToken) return;
      try {
        const res = await fetch('/api/v1/analytics/overview', {
          headers: { 'Authorization': `Bearer ${authToken}` }
        });
        if (res.status === 401) {
          handleUnauthorized('Session expired. Please sign in again.');
          return;
        }
        if (!res.ok) return;
        const data = await res.json();
        if (!data || data.total_queries === undefined) return;

        document.getElementById('kpi-queries').innerText = data.total_queries;
        document.getElementById('kpi-cache-rate').innerText = ((data.cache_hit_rate || 0) * 100).toFixed(1) + '%';
        document.getElementById('kpi-latency').innerText = (data.average_latency_ms || 0).toFixed(0) + ' ms';
        document.getElementById('kpi-cost').innerText = '$' + (data.total_cost_usd || 0).toFixed(4);
        document.getElementById('kpi-hallucination').innerText = ((data.hallucination_rate || 0) * 100).toFixed(1) + '%';
        document.getElementById('kpi-satisfaction').innerText = ((data.positive_feedback_rate || 0) * 100).toFixed(0) + '%';

        document.getElementById('score-groundedness').innerText = (data.average_groundedness || 1).toFixed(2);
        document.getElementById('bar-groundedness').style.width = ((data.average_groundedness || 1) * 100) + '%';

        document.getElementById('score-context').innerText = (data.average_context_relevance || 1).toFixed(2);
        document.getElementById('bar-context').style.width = ((data.average_context_relevance || 1) * 100) + '%';

        document.getElementById('score-answer').innerText = (data.average_answer_relevance || 1).toFixed(2);
        document.getElementById('bar-answer').style.width = ((data.average_answer_relevance || 1) * 100) + '%';

        const modelsTable = document.getElementById('models-table-body');
        const breakdown = data.model_breakdown || {};
        const models = Object.keys(breakdown);
        if (models.length === 0) {
          modelsTable.innerHTML = '<tr><td colspan="4" class="px-6 py-6 text-center text-heritage-muted">No query data recorded yet.</td></tr>';
        } else {
          modelsTable.innerHTML = models.map(m => `
            <tr>
              <td class="px-6 py-3.5 font-bold text-heritage-ink">${escapeHtml(m)}</td>
              <td class="px-6 py-3.5 font-mono text-heritage-muted">${breakdown[m]}</td>
              <td class="px-6 py-3.5 font-mono text-brand-600 font-bold">$${((data.cost_by_model && data.cost_by_model[m]) || 0).toFixed(5)}</td>
              <td class="px-6 py-3.5 text-heritage-brass font-bold">${m.includes('cache') ? 'Sub-1ms O(1)' : 'Full Pipeline'}</td>
            </tr>
          `).join('');
        }
      } catch (e) {
        console.error('Analytics load error', e);
      }
    }

    function escapeHtml(str) {
      if (!str) return '';
      return String(str).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }
  </script>
  <!-- MOBILE BOTTOM NAVIGATION BAR -->
  <nav class="md:hidden fixed bottom-0 left-0 right-0 z-40 bg-heritage-card/95 backdrop-blur-md border-t border-heritage-sand px-3 py-2 flex items-center justify-around shadow-lg">
    <button onclick="switchTab('chat')" id="mobile-tab-btn-chat" class="flex-1 flex flex-col items-center gap-1 text-[10px] font-bold text-brand-600 transition">
      <i class="fa-solid fa-message text-base"></i>
      <span>Chat</span>
    </button>
    <button onclick="switchTab('documents')" id="mobile-tab-btn-documents" class="flex-1 flex flex-col items-center gap-1 text-[10px] font-bold text-heritage-muted hover:text-heritage-ink transition">
      <i class="fa-solid fa-layer-group text-base"></i>
      <span>Documents</span>
    </button>
    <button onclick="switchTab('analytics')" id="mobile-tab-btn-analytics" class="flex-1 flex flex-col items-center gap-1 text-[10px] font-bold text-heritage-muted hover:text-heritage-ink transition">
      <i class="fa-solid fa-chart-simple text-base"></i>
      <span>Telemetry</span>
    </button>
  </nav>
</body>
</html>
"""

DASHBOARD_HTML = (
    _DASHBOARD_TEMPLATE.replace("__EK_HALLMARK_HEADER__", _hallmark_svg("w-9 h-9 sm:w-10 sm:h-10 shrink-0 shadow-sm"))
    .replace("__EK_HALLMARK_AVATAR__", _hallmark_svg("w-8 h-8 sm:w-9 sm:h-9 shrink-0 shadow-xs"))
    .replace("__EK_HALLMARK_MODAL__", _hallmark_svg("w-8 h-8 shrink-0"))
)
