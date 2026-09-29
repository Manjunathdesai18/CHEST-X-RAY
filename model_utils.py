import sys, os
import torch
import torch.nn.functional as F
import torchvision
import skimage.io
import skimage.transform
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import torchxrayvision as xrv

class XRayAnalyzer:
    def __init__(self):
        print("Initializing models...")
        self.transform = torchvision.transforms.Compose([xrv.datasets.XRayCenterCrop(), xrv.datasets.XRayResizer(512)])
        self.transform_seg = torchvision.transforms.Compose([xrv.datasets.XRayCenterCrop()])
        
        models_dir = os.path.join(os.path.dirname(__file__), 'models')

        
        # Load Classification Model
        # metadata for "densenet121-res224-all" matches default structure roughly, 
        # but we load exact metadata from the saved model file.
        # Load Classification Model (ResNet50)
        # Satisfies Module 2 requirement: "Use deep feature extractors (VGG16, ResNet50...)"
        print("Loading ResNet50 model...")
        self.model = xrv.models.ResNet(weights="resnet50-res512-all")
        
        # Verify pathologies are loaded
        if not hasattr(self.model, 'pathologies') or not self.model.pathologies:
             self.model.pathologies = self.model.targets

        self.model.eval()
        
        # Load Segmentation Model
        self.seg_model = xrv.baseline_models.chestx_det.PSPNet(cache_dir=models_dir)
        self.seg_model.eval()
        print("Models initialized.")

    def get_cam(self, img_tensor, target_class_idx):
        # Manual forward pass to getting spatial features from ResNet
        with torch.no_grad():
             x = self.model.model.conv1(img_tensor)
             x = self.model.model.bn1(x)
             x = self.model.model.relu(x)
             x = self.model.model.maxpool(x)
             x = self.model.model.layer1(x)
             x = self.model.model.layer2(x)
             x = self.model.model.layer3(x)
             spatial_feats = self.model.model.layer4(x) 
             
        weights = self.model.model.fc.weight[target_class_idx]
        
        # CAM Calculation
        cam = (weights.view(1, -1, 1, 1) * spatial_feats).sum(dim=1)
        cam = F.relu(cam)
        cam = cam - cam.min()
        cam = cam / (cam.max() + 1e-8)
        cam = F.interpolate(cam.unsqueeze(0), size=img_tensor.shape[2:], mode='bilinear', align_corners=False)
        return cam.squeeze()

    def process_image(self, img_path, output_dir):
        os.makedirs(output_dir, exist_ok=True)
        filename = os.path.basename(img_path)
        base_name = os.path.splitext(filename)[0]
        
        # Paths for output files
        orig_path = os.path.join(output_dir, f"{base_name}_orig.png")
        heatmap_path = os.path.join(output_dir, f"{base_name}_heatmap.png")
        seg_path = os.path.join(output_dir, f"{base_name}_seg.png")
        
        # 1. Load and Preprocess
        img_orig = skimage.io.imread(img_path)
        img = xrv.datasets.normalize(img_orig, 255)
        if len(img.shape) > 2:
            img = img.mean(2)
        img = img[None, ...]
        
        # Tensor for Classification
        img_tensor = self.transform(img)
        img_tensor = torch.from_numpy(img_tensor).unsqueeze(0)
        
        # Save Original (processed)
        plt.imsave(orig_path, img_tensor[0,0].numpy(), cmap='gray')
        
        # 2. Classification & Heatmap
        with torch.no_grad():
            preds = self.model(img_tensor).cpu().numpy()[0]
        
        pred_dict = dict(zip(self.model.pathologies, preds))
        
        top_idx = np.argmax(preds)
        cam = self.get_cam(img_tensor, top_idx)
        
        # Save Heatmap
        try:
            plt.figure(figsize=(8,8))
            plt.imshow(img_tensor[0,0].detach().cpu().numpy(), cmap='gray')
            plt.imshow(cam.detach().cpu().numpy(), cmap='jet', alpha=0.5)
            plt.axis('off')
            plt.savefig(heatmap_path) # Removed bbox_inches='tight' to avoid potential Windows OSError
        finally:
            plt.close('all')
        
        # 3. Segmentation
        img_seg_tensor = self.transform_seg(img)
        img_seg_tensor = torch.from_numpy(img_seg_tensor).float().unsqueeze(0)
        
        with torch.no_grad():
            seg_output = self.seg_model(img_seg_tensor)
            
        seg_output = torch.sigmoid(seg_output)
        mask = seg_output[0].cpu().numpy() > 0.5
        
        # Save Segmentation
        try:
            plt.figure(figsize=(8,8))
            img_display = torch.nn.functional.interpolate(img_seg_tensor, size=(512, 512), mode='bilinear', align_corners=False)
            plt.imshow(img_display[0,0].detach().cpu().numpy(), cmap='gray')
            
            colors = plt.cm.rainbow(np.linspace(0, 1, len(self.seg_model.targets)))
            for i, target in enumerate(self.seg_model.targets):
                if mask[i].sum() > 0:
                    color_mask = np.zeros((*mask[i].shape, 4))
                    color_mask[mask[i]] = colors[i]
                    plt.imshow(color_mask, alpha=0.3)
            plt.axis('off')
            plt.savefig(seg_path) # Removed bbox_inches='tight'
        finally:
            plt.close('all')
        
        return {
            "predictions": sorted(pred_dict.items(), key=lambda item: item[1], reverse=True),
            "original_image": os.path.basename(orig_path),
            "source_filename": filename, # Raw filename for report generation reference
            "heatmap_image": os.path.basename(heatmap_path),
            "segmentation_image": os.path.basename(seg_path)
        }
