import { createContext, useContext, useEffect, useState, type ReactNode } from 'react';
import { en, type Messages } from './en';
import { kk } from './kk';
import { ru } from './ru';

export const languages = { kk: 'Қазақша', en: 'English', ru: 'Русский' } as const;
export type Locale = keyof typeof languages;
export type ContentTranslations<T> = Partial<Record<Exclude<Locale, 'en'>, T>>;

export function localizeContent<T>(locale: Locale, english: T, translations?: ContentTranslations<T>) {
  const translated = locale === 'en' ? undefined : translations?.[locale];
  return translated === undefined
    ? { lang: 'en', value: english }
    : { lang: locale, value: translated };
}
const catalogs: Record<Locale, Messages> = { kk, en, ru };
const storageKey = 'koddapter.language';

export function isLocale(value: unknown): value is Locale {
  return typeof value === 'string' && Object.hasOwn(languages, value);
}

function readLocale(): Locale {
  try {
    const saved = window.localStorage.getItem(storageKey);
    if (isLocale(saved)) return saved;
  } catch {
    // Storage can be unavailable in a private or embedded browser.
  }
  return 'en';
}

type LanguageContextValue = {
  locale: Locale;
  setLocale: (value: Locale) => void;
  t: Messages;
  label: (key: string) => string;
};

const LanguageContext = createContext<LanguageContextValue | null>(null);

export function LanguageProvider({ children }: { children: ReactNode }) {
  const [locale, updateLocale] = useState<Locale>(readLocale);
  const t = catalogs[locale];
  const setLocale = (value: Locale) => {
    updateLocale(value);
    try {
      window.localStorage.setItem(storageKey, value);
    } catch {
      // The selected language still applies for this session.
    }
  };
  useEffect(() => {
    document.documentElement.lang = locale;
  }, [locale]);
  const label = (key: string) =>
    Object.hasOwn(t, key) ? String(t[key as keyof Messages]) : t.unavailable;
  return (
    <LanguageContext.Provider value={{ locale, setLocale, t, label }}>
      {children}
    </LanguageContext.Provider>
  );
}

export function useLanguage() {
  const value = useContext(LanguageContext);
  if (!value) throw new Error('LanguageProvider is missing');
  return value;
}
