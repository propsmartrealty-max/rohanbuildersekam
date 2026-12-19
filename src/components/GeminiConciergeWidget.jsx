import React, { useState, useRef, useEffect } from 'react';
import { Sparkles, X, Send, MessageCircle } from 'lucide-react';
import { trackConversion } from '../utils/analytics';

const QUICK_PROMPTS = [
  '2, 3 & 4 BHK prices & carpet area?',
  'Explain Level 14 Sky Ground',
  'MahaRERA IDs & possession date?',
  'Distance to Metro Line 3 & Hinjawadi?',
];

export default function GeminiConciergeWidget() {
  const [isOpen, setIsOpen] = useState(false);
  const [input, setInput] = useState('');
  const [loading, setLoading] = useState(false);
  const [messages, setMessages] = useState([
    {
      role: 'model',
      text: 'Welcome to Rohan Ekam, Balewadi. Ask me about 2/3/4 BHK floor plans, 2026 all-in pricing, Level 14 Sky Ground, Mivan specs, or MahaRERA P52100052298.',
    },
  ]);
  const endRef = useRef(null);

  useEffect(() => {
    if (isOpen) {
      endRef.current?.scrollIntoView({ behavior: 'smooth' });
    }
  }, [messages, isOpen]);

  const sendMessage = async (textOverride) => {
    const query = (textOverride ?? input).trim();
    if (!query || loading) return;

    const nextMessages = [...messages, { role: 'user', text: query }];
    setMessages(nextMessages);
    if (!textOverride) setInput('');
    setLoading(true);
    trackConversion('gemini_concierge_query', { query_length: query.length });

    try {
      const res = await fetch('/api/gemini', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: query,
          history: messages.slice(-6),
        }),
      });
      const data = await res.json();
      if (res.ok && data?.reply) {
        setMessages((prev) => [
          ...prev,
          {
            role: 'model',
            text: data.reply,
            citations: Array.isArray(data.citations) ? data.citations : [],
          },
        ]);
      } else {
        setMessages((prev) => [
          ...prev,
          {
            role: 'model',
            text:
              data?.fallback ||
              'Our AI desk is temporarily busy. Reach our Relationship Desk directly on WhatsApp at +91 7744009295.',
          },
        ]);
      }
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          role: 'model',
          text: 'Unable to connect right now. Please WhatsApp our Authorised Relationship Desk at +91 7744009295 for instant floor plans & pricing.',
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed bottom-16 right-4 z-40 sm:bottom-20 sm:right-6">
      {!isOpen ? (
        <button
          type="button"
          onClick={() => {
            setIsOpen(true);
            trackConversion('gemini_concierge_open');
          }}
          aria-label="Open Rohan Ekam AI Concierge"
          className="flex items-center gap-2 rounded-full bg-stone-900 px-4 py-3 text-xs font-semibold text-white shadow-xl border border-stone-700 hover:bg-emerald-900 transition-colors min-h-[44px]"
        >
          <Sparkles className="w-4 h-4 text-amber-300" aria-hidden="true" />
          <span>Ask Ekam AI</span>
        </button>
      ) : (
        <div
          role="dialog"
          aria-label="Rohan Ekam Gemini AI Concierge"
          className="w-[330px] sm:w-[370px] rounded-2xl bg-[#FAF8F5] border border-stone-300 shadow-2xl overflow-hidden flex flex-col max-h-[75vh]"
        >
          <div className="flex items-center justify-between px-4 py-3 bg-stone-900 text-white">
            <div className="flex items-center gap-2">
              <Sparkles className="w-4 h-4 text-amber-300" aria-hidden="true" />
              <div>
                <p className="text-xs font-bold leading-tight">Rohan Ekam AI Concierge</p>
                <p className="text-[10px] text-stone-300">Powered by Google Gemini • Balewadi</p>
              </div>
            </div>
            <button
              type="button"
              onClick={() => setIsOpen(false)}
              aria-label="Close AI Concierge"
              className="p-1.5 rounded-full hover:bg-stone-800 text-stone-300 hover:text-white"
            >
              <X className="w-4 h-4" aria-hidden="true" />
            </button>
          </div>

          <div className="p-3 overflow-y-auto space-y-2.5 flex-1 text-xs bg-[#F5F2EB]">
            {messages.map((m, idx) => (
              <div
                key={idx}
                className={`rounded-xl px-3 py-2 leading-relaxed whitespace-pre-line ${
                  m.role === 'user'
                    ? 'bg-stone-900 text-white ml-8'
                    : 'bg-white text-stone-800 border border-stone-200 mr-4'
                }`}
              >
                <p className="whitespace-pre-line">{m.text}</p>
                {Array.isArray(m.citations) && m.citations.length > 0 && (
                  <div className="mt-2 pt-1.5 border-t border-stone-200 flex flex-wrap gap-1.5">
                    {m.citations.map((c) => (
                      <a
                        key={c.url}
                        href={c.url}
                        className="inline-block text-[10px] font-semibold text-emerald-900 bg-emerald-50 border border-emerald-200 rounded-full px-2 py-0.5 hover:bg-emerald-100 no-underline"
                      >
                        {c.label} &rarr;
                      </a>
                    ))}
                  </div>
                )}
              </div>
            ))}
            {loading && (
              <div className="rounded-xl px-3 py-2 bg-white text-stone-500 border border-stone-200 mr-8 text-[11px]">
                Checking verified Rohan Ekam dossier...
              </div>
            )}
            <div ref={endRef} />
          </div>

          <div className="px-3 py-2 bg-white border-t border-stone-200 flex flex-wrap gap-1.5">
            {QUICK_PROMPTS.map((q) => (
              <button
                key={q}
                type="button"
                onClick={() => sendMessage(q)}
                disabled={loading}
                className="text-[10px] px-2.5 py-1 rounded-full bg-stone-100 hover:bg-amber-100 text-stone-800 border border-stone-200 transition-colors"
              >
                {q}
              </button>
            ))}
          </div>

          <form
            onSubmit={(e) => {
              e.preventDefault();
              sendMessage();
            }}
            className="flex items-center gap-2 p-2.5 bg-white border-t border-stone-200"
          >
            <input
              type="text"
              value={input}
              onChange={(e) => setInput(e.target.value)}
              placeholder="Ask about price, RERA, or Balewadi..."
              aria-label="Ask Rohan Ekam AI Concierge"
              className="flex-1 text-xs px-3 py-2 rounded-full border border-stone-300 bg-[#FAF8F5] text-stone-900 focus:outline-none focus:border-emerald-700"
            />
            <button
              type="submit"
              disabled={loading || !input.trim()}
              aria-label="Send message"
              className="p-2 rounded-full bg-emerald-800 text-white hover:bg-emerald-900 disabled:opacity-50"
            >
              <Send className="w-3.5 h-3.5" aria-hidden="true" />
            </button>
            <a
              href="https://wa.me/917744009295"
              target="_blank"
              rel="noreferrer"
              aria-label="Chat on WhatsApp"
              className="p-2 rounded-full bg-stone-100 text-emerald-800 hover:bg-emerald-100"
            >
              <MessageCircle className="w-3.5 h-3.5" aria-hidden="true" />
            </a>
          </form>
        </div>
      )}
    </div>
  );
}
