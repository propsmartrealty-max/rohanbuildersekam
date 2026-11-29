import React from 'react';

/**
 * RohanEkamLogo Component
 * Renders the official transparent ROHAN EKAM BALEWADI brand emblem
 * with explicit aspect-locked dimensions (zero CLS) and liquid-glass motion.
 */
export default function RohanEkamLogo({
  variant = 'lockup',
  size = 'md',
  className = '',
}) {
  if (variant === 'badge') {
    return (
      <div className={`relative group inline-flex items-center justify-center ${className}`}>
        <div className="relative w-12 h-12 rounded-2xl bg-[#FAF8F5]/95 border border-stone-300/80 p-1.5 shadow-md overflow-hidden flex items-center justify-center">
          <img
            src="/rohan-ekam-logo-nav.webp"
            alt="Rohan Ekam Balewadi Pune Official Brand Icon"
            width="260"
            height="142"
            decoding="async"
            className="w-full h-full object-contain transition-transform duration-300 group-hover:scale-105"
          />
        </div>
      </div>
    );
  }

  if (variant === 'stacked') {
    return (
      <div className={`flex flex-col items-center justify-center select-none group ${className}`}>
        <img
          src="/rohan-ekam-logo.webp"
          alt="Rohan Ekam Balewadi Pune by Rohan Builders — Official Logo"
          width="719"
          height="393"
          decoding="async"
          className="h-20 sm:h-28 w-auto object-contain transition-transform duration-300 group-hover:scale-105 drop-shadow-[0_4px_14px_rgba(28,25,23,0.08)]"
        />
      </div>
    );
  }

  const lockupHeightClass =
    size === 'lg'
      ? 'h-14 sm:h-16'
      : size === 'sm'
      ? 'h-8'
      : 'h-9 sm:h-10';

  // Default: 'lockup' (Navbar Floating Pill, Modal Header & Footer)
  return (
    <div className={`inline-flex items-center select-none group shrink-0 ${className}`}>
      <img
        src="/rohan-ekam-logo-nav.webp"
        alt="Rohan Ekam Balewadi Pune by Rohan Builders — Official Logo"
        width="260"
        height="142"
        decoding="async"
        className={`${lockupHeightClass} w-auto object-contain transition-transform duration-300 group-hover:scale-105 drop-shadow-xs`}
      />
    </div>
  );
}
