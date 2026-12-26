import { CommonModule } from '@angular/common';
import { Component, OnInit, inject } from '@angular/core';
import { ActivatedRoute, RouterLink } from '@angular/router';

import { formatAge, formatClockTime } from '../../core/format';
import { Evidence, EmailDetail, GithubDetail, ItemDetail, JiraDetail, SlackDetail } from '../../core/models';
import { ItemService } from '../../services/item.service';
import { AiPanelComponent } from '../../shared/ai-panel/ai-panel.component';
import { SeverityBadgeComponent } from '../../shared/severity-badge/severity-badge.component';

type ItemAction = 'snoozed' | 'not_relevant' | 'resolved' | null;

@Component({
  selector: 'app-item-detail',
  standalone: true,
  imports: [CommonModule, RouterLink, AiPanelComponent, SeverityBadgeComponent],
  templateUrl: './item-detail.component.html'
})
export class ItemDetailComponent implements OnInit {
  private itemService = inject(ItemService);
  private route = inject(ActivatedRoute);

  item: ItemDetail | null = null;
  loading = true;
  notFound = false;
  action: ItemAction = null;

  formatAge = formatAge;
  formatClockTime = formatClockTime;

  ngOnInit(): void {
    const id = Number(this.route.snapshot.paramMap.get('id'));
    this.itemService.get(id).subscribe({
      next: (item) => {
        this.item = item;
        this.loading = false;
      },
      error: () => {
        this.notFound = true;
        this.loading = false;
      }
    });
  }

  setAction(action: ItemAction): void {
    this.action = this.action === action ? null : action;
  }

  detailSummary(evidence: Evidence): string {
    if (!evidence.details) {
      return '';
    }
    switch (evidence.source) {
      case 'jira': {
        const d = evidence.details as JiraDetail;
        return `${d.issueType} · ${d.status} · ${d.priority} priority · assigned to ${d.assignee}`;
      }
      case 'github': {
        const d = evidence.details as GithubDetail;
        return `PR #${d.prNumber} · ${d.branch} → ${d.baseBranch} · ${d.state} · CI ${d.ciStatus} · +${d.additions}/-${d.deletions}`;
      }
      case 'slack': {
        const d = evidence.details as SlackDetail;
        const reactions = d.reactions.map((r) => `${r.emoji} ${r.count}`).join(' ');
        return `${d.channel} · ${d.threadReplyCount} replies${reactions ? ' · ' + reactions : ''}`;
      }
      case 'email': {
        const d = evidence.details as EmailDetail;
        return `To: ${d.toAddresses.join(', ')}${d.ccAddresses.length ? ' · Cc: ' + d.ccAddresses.join(', ') : ''}`;
      }
      default:
        return '';
    }
  }
}
