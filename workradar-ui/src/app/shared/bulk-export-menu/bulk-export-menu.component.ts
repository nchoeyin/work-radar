import { CommonModule } from '@angular/common';
import { Component, HostListener, Input } from '@angular/core';

import { buildBulkSummaryText, downloadBulkPdf } from '../../core/export';
import { PriorityFeedItem } from '../../core/models';

@Component({
  selector: 'app-bulk-export-menu',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div class="relative inline-block text-left" (click)="$event.stopPropagation()">
      <button
        type="button"
        (click)="toggle()"
        [disabled]="items.length === 0"
        class="flex items-center gap-1.5 rounded-lg border border-card-border bg-white px-3.5 py-2 text-sm font-medium text-slate-600 hover:border-primary-blue hover:text-primary-blue disabled:cursor-not-allowed disabled:opacity-50"
      >
        Export {{ label }} ({{ items.length }})
        <svg class="h-3.5 w-3.5" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.8">
          <path d="M5 8l5 5 5-5" stroke-linecap="round" stroke-linejoin="round" />
        </svg>
      </button>
      @if (open) {
        <div class="absolute right-0 z-20 mt-1 w-52 overflow-hidden rounded-lg border border-card-border bg-white py-1 shadow-lg">
          <button
            type="button"
            (click)="copy()"
            class="block w-full px-3 py-2 text-left text-xs font-medium text-slate-700 hover:bg-page-bg"
          >
            {{ copied ? 'Copied to clipboard' : 'Copy summary (' + items.length + ')' }}
          </button>
          <button
            type="button"
            (click)="downloadPdf()"
            class="block w-full px-3 py-2 text-left text-xs font-medium text-slate-700 hover:bg-page-bg"
          >
            Download PDF ({{ items.length }})
          </button>
        </div>
      }
    </div>
  `
})
export class BulkExportMenuComponent {
  @Input({ required: true }) items: PriorityFeedItem[] = [];
  @Input() label = 'items';

  open = false;
  copied = false;

  @HostListener('document:click')
  closeOnOutsideClick(): void {
    this.open = false;
  }

  toggle(): void {
    if (this.items.length === 0) {
      return;
    }
    this.open = !this.open;
  }

  copy(): void {
    navigator.clipboard.writeText(buildBulkSummaryText(this.items, this.label)).then(() => {
      this.copied = true;
      setTimeout(() => {
        this.copied = false;
        this.open = false;
      }, 1200);
    });
  }

  downloadPdf(): void {
    downloadBulkPdf(this.items, this.label);
    this.open = false;
  }
}
