import { Routes } from '@angular/router';

export const routes: Routes = [
  { path: '', pathMatch: 'full', redirectTo: 'dashboard' },
  {
    path: 'dashboard',
    loadComponent: () => import('./pages/dashboard/dashboard.component').then((m) => m.DashboardComponent)
  },
  {
    path: 'priority-feed',
    loadComponent: () =>
      import('./pages/priority-feed/priority-feed.component').then((m) => m.PriorityFeedComponent)
  },
  {
    path: 'items/:id',
    loadComponent: () =>
      import('./pages/item-detail/item-detail.component').then((m) => m.ItemDetailComponent)
  },
  {
    path: 'search',
    loadComponent: () => import('./pages/search/search.component').then((m) => m.SearchComponent)
  },
  { path: '**', redirectTo: 'dashboard' }
];
